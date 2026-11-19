import unittest

from .workflow import Purpose, run_workflow


class WorkflowTests(unittest.TestCase):
    def test_request_is_gated_before_any_agent_runs(self):
        agent_calls = []
        result = run_workflow(
            'make a plan',
            [lambda purpose, previous: agent_calls.append(purpose) or 'draft'],
            lambda purpose, proposal: False,
        )
        self.assertEqual(result.status, 'denied')
        self.assertEqual(result.calls, 0)
        self.assertEqual(agent_calls, [])

    def test_every_agent_shares_the_same_immutable_purpose(self):
        purposes = []

        def first(purpose: Purpose, previous: tuple[str, ...]) -> str:
            purposes.append(purpose)
            self.assertEqual(previous, ())
            return 'draft'

        def second(purpose: Purpose, previous: tuple[str, ...]) -> str:
            purposes.append(purpose)
            self.assertEqual(previous, ('draft',))
            self.assertEqual(purpose.success_criteria, ('three ordered steps',))
            self.assertEqual(purpose.constraints, ('do not execute anything',))
            self.assertEqual(purpose.non_goals, ('do not add dependencies',))
            return 'reviewed result'

        result = run_workflow(
            'make a plan',
            [first, second],
            lambda _purpose, _proposal: True,
            success_criteria=('three ordered steps',),
            constraints=('do not execute anything',),
            non_goals=('do not add dependencies',),
        )
        self.assertEqual(result.status, 'completed')
        self.assertIs(purposes[0], purposes[1])
        self.assertEqual(result.text, 'reviewed result')

    def test_rejected_proposal_is_not_returned_or_forwarded(self):
        seen = []
        agents = [
            lambda _purpose, _previous: 'draft',
            lambda _purpose, previous: seen.append(previous) or 'should not run',
        ]
        result = run_workflow(
            'make a plan',
            agents,
            lambda _purpose, proposal: proposal != 'draft',
        )
        self.assertEqual(result.status, 'denied')
        self.assertEqual(result.text, '')
        self.assertEqual(seen, [])

    def test_call_limit_stops_without_partial_final_text(self):
        calls = []

        def make_agent(label):
            return lambda _purpose, _previous: calls.append(label) or label

        result = run_workflow(
            'make a plan',
            [make_agent('plan'), make_agent('review'), make_agent('synthesize')],
            lambda _purpose, _proposal: True,
            max_calls=2,
        )
        self.assertEqual(result.status, 'call_limit')
        self.assertEqual(result.text, '')
        self.assertEqual(calls, ['plan', 'review'])

    def test_empty_request_is_rejected(self):
        with self.assertRaises(ValueError):
            run_workflow('  ', [lambda _purpose, _previous: 'ok'], lambda _purpose, _proposal: True)


if __name__ == '__main__':
    unittest.main()
