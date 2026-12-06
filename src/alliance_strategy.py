"""Module 6: conservative, joint FTC driver planning (not calibrated prediction)."""
from __future__ import annotations
from collections import defaultdict
from math import isfinite

RANGES = ('close', 'far')
MIN_MATCHES, MIN_SHOTS, MIN_SECONDS = 2, 10, 30
DEFENSE_MARGIN = 3.0  # points/min; heuristic, not fitted
EXTRA_FIELDS = ('strategy_verified', 'close_attempts', 'close_makes', 'close_points',
                'close_seconds', 'far_attempts', 'far_makes', 'far_points', 'far_seconds',
                'defense_target', 'defense_seconds', 'defense_points_denied', 'defense_penalty_points')


def number(value):
    """Blank and nonfinite are unknown, never zero."""
    try:
        x = float(value)
        return x if isfinite(x) and x >= 0 else None
    except (TypeError, ValueError):
        return None


def verified(value):
    return value is True or str(value).strip().lower() in ('true', '1', 'yes')


def select_history(rows, season, event, match, prior_events=()):
    """Event-local strict pre-match cutoff; prior events must be explicitly earlier.

    This is match-order filtering, not proof of historical availability. For replay,
    supply only snapshots actually available at the cutoff.
    """
    earlier = set(prior_events)
    if event in earlier:
        raise ValueError('Current event cannot be a prior event')
    out, seen = [], set()
    for row in rows:
        if str(row.get('season')) != str(season) or row.get('match_level') != 'qualification':
            continue
        ev, q, tid = row.get('event_code'), number(row.get('match_number')), number(row.get('team_id'))
        if q is None or tid is None or q != int(q) or tid != int(tid) or q < 1 or tid < 1:
            continue
        if not (ev in earlier or (ev == event and q < match)):
            continue
        key = (ev, int(q), int(tid))
        if key in seen:
            raise ValueError(f'Duplicate observation: {key}')
        seen.add(key)
        out.append(dict(row, team_id=int(tid)))
    return out


def shooting(rows, distance):
    vals = []
    for r in rows:
        if not verified(r.get('strategy_verified')):
            continue
        a, m, p, s = (number(r.get(f'{distance}_{k}')) for k in ('attempts','makes','points','seconds'))
        if None in (a,m,p,s) or a != int(a) or m != int(m) or m > a or s <= 0 or (m == 0 and p > 0):
            continue
        vals.append((a,m,p,s))
    a,m,p,s = (sum(v[i] for v in vals) for i in range(4))
    enough = len(vals) >= MIN_MATCHES and a >= MIN_SHOTS and s >= MIN_SECONDS
    return dict(matches=len(vals), attempts=a, accuracy=m/a if a else None,
                points_per_minute=60*p/s if s else None, sufficient=enough)


def defense(rows, target):
    vals = []
    for r in rows:
        if not verified(r.get('strategy_verified')) or number(r.get('defense_target')) != target:
            continue
        s,d,p = (number(r.get(k)) for k in ('defense_seconds','defense_points_denied','defense_penalty_points'))
        if None not in (s,d,p) and s > 0:
            vals.append((s,d,p))
    s,d,p = (sum(v[i] for v in vals) for i in range(3))
    return dict(matches=len(vals), net_denial_per_minute=60*(d-p)/s if s else None,
                sufficient=len(vals)>=MIN_MATCHES and s>=MIN_SECONDS)


def profile(rows):
    scores = [number(r.get('reported_overall')) for r in rows if verified(r.get('verified_robot_score'))]
    scores = [v for v in scores if v is not None]
    raw = [number(r.get('reported_overall')) for r in rows if not verified(r.get('verified_robot_score'))]
    raw = [v for v in raw if v is not None]
    stats = {d:shooting(rows,d) for d in RANGES}
    strengths, weaknesses = [], []
    for key, label in [('auto_leave','auto leave'),('auto_park','auto park'),('teleop_park','teleop park')]:
        known = [number(r.get(key)) for r in rows]
        known = [x for x in known if x in (0,1)]
        if len(known)>=2:
            rate = sum(known)/len(known)
            if rate >= .75: strengths.append(f'{label}: {sum(known):g}/{len(known)} recorded')
            elif rate <= .5: weaknesses.append(f'{label}: {sum(known):g}/{len(known)} recorded')
    for d,v in stats.items():
        if v['sufficient']:
            (strengths if v['accuracy']>=.65 else weaknesses).append(f"{d} accuracy {v['accuracy']:.0%} ({v['attempts']:g} attempts)")
    if not any(v['sufficient'] for v in stats.values()): weaknesses.append('Insufficient verified range data')
    return dict(observations=len(rows), average=sum(scores)/len(scores) if scores else None,
                verified_score_count=len(scores), unverified_mean=sum(raw)/len(raw) if raw else None,
                strengths=strengths or ['Not established'], weaknesses=weaknesses or ['Not established'], ranges=stats)


def recommend_strategy(rows, *, season, event, match, ours, partner, opponents,
                       prior_events=(), unavailable=(), allowed_ranges=(), defense_legal=False):
    """Plan both robots together. Legal shooting ranges/defense must be confirmed.

    Range and defense rates use only explicitly verified observations. Unknown
    data yields a conditional, executable scoring-first plan, not invented rates.
    """
    ids = [ours, partner, *opponents]
    if len(ids)!=4 or len(set(ids))!=4 or any(type(x) is not int or x<=0 for x in ids):
        raise ValueError('Supply four distinct positive team IDs')
    if type(match) is not int or match<1: raise ValueError('Invalid match number')
    allowed = tuple(d for d in RANGES if d in allowed_ranges)
    inactive = set(unavailable)
    by = defaultdict(list)
    for r in select_history(rows,season,event,match,prior_events): by[r['team_id']].append(r)
    profiles = {t:profile(by[t]) for t in ids}
    plans = {}
    for t in (ours,partner):
        stats = profiles[t]['ranges']
        options = [d for d in allowed if stats[d]['sufficient']]
        best = max(options,key=lambda d:stats[d]['points_per_minute'],default=None)
        if best:
            instruction = f'Shoot {best}; best measured points/min among eligible ranges.'
        elif allowed:
            instruction = f'Provisional: test {allowed[0]} first; use the most reliable legal range in warm-up.'
        else:
            instruction = 'Confirm legal ranges, then test close and far if permitted; use the more reliable range.'
        plans[t] = dict(role='unavailable' if t in inactive else 'offense', shooting_range=best,
                        shooting_instruction='Do not assign tasks' if t in inactive else instruction,
                        defense_target=None, defense_fraction=0.0, expected_scoring_rate=stats[best]['points_per_minute'] if best else None,
                        range_evidence='measured' if best else 'provisional')
    active = [t for t in (ours,partner) if t not in inactive]
    # Only one defender; compare marginal net denial against own lost scoring.
    # Target-specific net denial already subtracts penalty costs. Cap at known target output.
    candidates=[]
    if defense_legal and len(active)==2 and all(plans[t]['expected_scoring_rate'] is not None for t in active):
        for t in active:
            for target in opponents:
                if target in inactive: continue
                d=defense(by[t],target)
                target_rates=[v['points_per_minute'] for v in profiles[target]['ranges'].values() if v['sufficient']]
                if not d['sufficient'] or not target_rates: continue
                gain=min(d['net_denial_per_minute'],max(target_rates))-plans[t]['expected_scoring_rate']
                if gain>DEFENSE_MARGIN:
                    fraction=1.0 if d['matches']>=4 else .5
                    candidates.append((gain*fraction,t,target,fraction,gain))
    if candidates:
        _,t,target,fraction,gain=max(candidates,key=lambda v:(v[0],-v[1],-v[2]))
        plans[t].update(role='defense' if fraction==1 else 'hybrid',defense_target=target,
                        defense_fraction=fraction,net_advantage_per_minute=round(gain,2))
        if fraction==1:
            plans[t].update(shooting_range=None,shooting_instruction='Do not prioritize shooting; switch to scoring if defense stops helping.')
    for t in active:
        p=plans[t]
        p['priority']=('Legal positional defense against '+str(p['defense_target'])+'; avoid penalties and protected zones.' if p['defense_target'] else 'Prioritize reliable scoring and completed cycles.')
        if p['role']=='hybrid': p['priority'] += ' Alternate with scoring; reassess after each cycle.'
    both_same=len(active)==2 and plans[ours]['shooting_range'] is not None and plans[ours]['shooting_range']==plans[partner]['shooting_range']
    return dict(match=match,season=season,event=event,ours=ours,partner=partner,opponents=list(opponents),
                teams=profiles, robots=plans, confidence='evidence-based heuristic' if all(plans[t]['range_evidence']=='measured' for t in active) and active else 'provisional',
                autonomous='Agree on nonconflicting legal routes; each active robot runs its rehearsed routine.',
                coordination='Stagger entries or use distinct legal lanes at the same range.' if both_same else 'Separate scoring routes and communicate before crossing; keep the scorer clear.',
                endgame='Reserve time for reliable legal endgame actions; do not trade them for an uncertain last shot.',
                fallback='If shots repeatedly miss, use a rehearsed legal alternative. If defense causes penalties or fails to reduce scoring, return to offense. Reassess with partner.',
                warning='Not calibrated win probabilities. Handwritten averages are unverified and are not used to assign roles. Confirm rules and current robot availability.')


def from_private_sheet(**kwargs):
    from src.private_scout_bridge import load_private_observations
    return recommend_strategy(load_private_observations(), **kwargs)


def driver_brief(plan):
    lines = [f"{plan['event']} Q{plan['match']} | {plan['confidence']}", 'MATCHUP']
    for t in (plan['ours'],plan['partner'],*plan['opponents']):
        p=plan['teams'][t]
        avg='unknown' if p['average'] is None else f"{p['average']:.1f} ({p['verified_score_count']} verified)"
        raw='' if p['unverified_mean'] is None else f"; handwritten mean {p['unverified_mean']:.1f} (unverified)"
        lines.append(f"{t}: avg {avg}{raw}; strengths: {', '.join(p['strengths'])}; weaknesses: {', '.join(p['weaknesses'])}")
    for t,label in ((plan['ours'],'US'),(plan['partner'],'PARTNER')):
        p=plan['robots'][t]
        lines.extend([f"{label} {t}: {p['role'].upper()}", p['shooting_instruction'],
                      p.get('priority','No tasks assigned.')])
    for k in ('autonomous','coordination','endgame','fallback','warning'):
        lines.append(f'{k.upper()}: {plan[k]}')
    return '\n'.join(lines)


def main():
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--season',type=int,default=2026)
    parser.add_argument('--event',required=True)
    parser.add_argument('--match',type=int,required=True)
    parser.add_argument('--ours',type=int,default=3470)
    parser.add_argument('--partner',type=int,required=True)
    parser.add_argument('--opponents',type=int,nargs=2,required=True)
    parser.add_argument('--prior-events',nargs='*',default=[])
    parser.add_argument('--unavailable',type=int,nargs='*',default=[])
    parser.add_argument('--allowed-ranges',choices=RANGES,nargs='*',default=[])
    parser.add_argument('--defense-legal',action='store_true')
    print(driver_brief(from_private_sheet(**vars(parser.parse_args()))))


if __name__=='__main__':
    main()
