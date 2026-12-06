import unittest
from src.alliance_strategy import recommend_strategy, select_history


def row(t,q,close=10,far=5,defense=None,denied=0,penalty=0,**kw):
    r=dict(season=2026,event_code='TEST',match_level='qualification',match_number=q,team_id=t,
           strategy_verified=True,close_attempts=10,close_makes=8,close_points=close,close_seconds=60,
           far_attempts=10,far_makes=5,far_points=far,far_seconds=60)
    if defense is not None:r.update(defense_target=defense,defense_seconds=60,defense_points_denied=denied,defense_penalty_points=penalty)
    return dict(r,**kw)


def plan(rows,**kw):
    return recommend_strategy(rows,season=2026,event='TEST',match=10,ours=1,partner=2,opponents=[3,4],allowed_ranges=['close','far'],defense_legal=True,**kw)

class StrategyTest(unittest.TestCase):
    def test_two_ranges(self):
        r=plan([row(1,q,20,5) for q in (1,2)]+[row(2,q,4,20) for q in (1,2)])
        self.assertEqual([r['robots'][i]['shooting_range'] for i in (1,2)],['close','far'])
        self.assertEqual([r['robots'][i]['role'] for i in (1,2)],['offense','offense'])
    def test_hybrid_or_defense_only_when_advantage(self):
        rows=[row(1,q,5,4,3,35) for q in (1,2,3,4)]+[row(2,q,25,10) for q in (1,2)]+[row(3,q,40,20) for q in (1,2)]
        r=plan(rows);self.assertEqual(r['robots'][1]['role'],'defense');self.assertEqual(r['robots'][1]['defense_target'],3);self.assertEqual(r['robots'][2]['role'],'offense')
        r=plan([v for v in rows if v['match_number']<=2]);self.assertEqual(r['robots'][1]['role'],'hybrid')
    def test_penalty_and_missing(self):
        rows=[row(1,q,5,4,3,30,30) for q in (1,2)]+[row(2,q,25,10) for q in (1,2)]+[row(3,q,40,20) for q in (1,2)]
        self.assertEqual(plan(rows)['robots'][1]['role'],'offense')
        r=plan([row(1,q,strategy_verified=False,reported_overall=100) for q in (1,2)])
        self.assertIsNone(r['robots'][1]['shooting_range']);self.assertIsNone(r['teams'][1]['average']);self.assertEqual(r['teams'][1]['unverified_mean'],100)
    def test_cutoff_and_absence(self):
        rows=[row(1,1),row(1,10),row(1,11),row(1,2,event_code='OLD'),row(1,2,season=2025)]
        self.assertEqual(len(select_history(rows,2026,'TEST',10)),1)
        self.assertEqual(len(select_history(rows,2026,'TEST',10,['OLD'])),2)
        self.assertEqual(plan(rows,unavailable=[2])['robots'][2]['role'],'unavailable')
    def test_duplicate_rejected(self):
        with self.assertRaises(ValueError):plan([row(1,1),row(1,1)])
    def test_no_unconfirmed_ranges(self):
        r=recommend_strategy([row(1,1),row(1,2)],season=2026,event='TEST',match=10,ours=1,partner=2,opponents=[3,4])
        self.assertIsNone(r['robots'][1]['shooting_range']);self.assertEqual(r['robots'][1]['role'],'offense')

if __name__=='__main__':unittest.main()
