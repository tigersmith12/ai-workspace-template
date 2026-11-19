import unittest

from .adapter import AdapterError, normalize_request, run_bounded_job


class AdapterTests(unittest.TestCase):
    def test_maps_chat_messages_to_a_provider_neutral_job(self):
        job = normalize_request({
            'model': 'example-model',
            'messages': [
                {'role': 'system', 'content': 'Be concise.'},
                {'role': 'user', 'content': 'Summarize this.'},
            ],
            'max_tokens': 80,
        })
        self.assertEqual(job.model, 'example-model')
        self.assertEqual(job.prompt, 'System: Be concise.\nUser: Summarize this.')
        self.assertEqual(job.max_tokens, 80)

    def test_rejects_invalid_and_overlong_requests(self):
        with self.assertRaises(AdapterError):
            normalize_request({'model': '', 'messages': []})
        with self.assertRaises(AdapterError):
            normalize_request(
                {'model': 'm', 'messages': [{'role': 'user', 'content': 'too long'}]},
                max_prompt_chars=2,
            )

    def test_async_polling_stops_at_the_configured_limit(self):
        poll_calls = []

        def poll(job_id):
            poll_calls.append(job_id)
            return {'done': False}

        job = normalize_request({'model': 'm', 'messages': [{'role': 'user', 'content': 'hello'}]})
        with self.assertRaises(TimeoutError):
            run_bounded_job(job, lambda _job: 'job-1', poll, max_polls=3)
        self.assertEqual(poll_calls, ['job-1', 'job-1', 'job-1'])

    def test_returns_a_completed_result_and_validates_it(self):
        job = normalize_request({'model': 'm', 'messages': [{'role': 'user', 'content': 'hello'}]})
        result = run_bounded_job(
            job,
            lambda _job: 'job-2',
            lambda _job_id: {'done': True, 'text': 'ready'},
        )
        self.assertEqual((result.job_id, result.model, result.text), ('job-2', 'm', 'ready'))


if __name__ == '__main__':
    unittest.main()
