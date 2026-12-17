"""Exercise publication and retries without network access or credentials."""
import unittest
from unittest.mock import Mock, patch
from uuid import uuid4

import feedback


class FeedbackTests(unittest.TestCase):
    def setUp(self):
        self.item = {
            "id": str(uuid4()),
            "report": {"kind": "idea", "locale": "en", "subject": "Add an option",
                       "details": "An explanation", "version": "", "system": ""},
        }
        self.ack = Mock()
        self.issue = {"number": 123, "user": {"login": "github-actions[bot]"}}

    def publish(self, responses):
        with patch.object(feedback, "request", side_effect=responses) as send, \
                patch.object(feedback.time, "sleep"), patch("builtins.print"):
            feedback.publish("test", [self.item], self.ack)
            return send

    def test_new_report(self):
        send = self.publish([[], self.issue])
        self.assertEqual(send.call_count, 2)
        self.assertEqual(send.call_args.args[0], feedback.ISSUES)
        self.assertEqual(send.call_args.args[2]["title"], "[Suggestion] Add an option")
        self.ack.assert_called_once_with(self.item["id"])

    def test_ack_retry_does_not_duplicate_an_issue(self):
        body = feedback.format_issue(self.item)["body"]
        send = self.publish([[{**self.issue, "body": body}]])
        self.assertEqual(send.call_count, 1)
        self.ack.assert_called_once_with(self.item["id"])

    def test_no_ack_on_failed_delivery_or_unexpected_actor(self):
        with self.assertRaises(ConnectionError):
            self.publish([[], ConnectionError()])
        with self.assertRaises(RuntimeError):
            self.publish([[], {"number": 1, "user": {"login": "other"}}])
        self.ack.assert_not_called()

    def test_user_text_cannot_insert_mentions_or_render_markdown(self):
        self.item["report"].update(subject="@someone closes #1", details="~~~\n\n![img](https://example.com/)\n~~~")
        issue = feedback.format_issue(self.item)
        self.assertNotIn("@someone", issue["title"])
        self.assertNotIn("#1", issue["title"])
        self.assertIn("\n    ![img]", issue["body"])


if __name__ == "__main__":
    unittest.main()
