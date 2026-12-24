"""Tests for full Codex stop/start around credential switches without real processes."""
import sys
import unittest
from unittest.mock import patch

import desktop_services


class CodexRestartTests(unittest.TestCase):
    def test_macos_stop_waits_for_app_server_exit_and_reports_running_app(self):
        if sys.platform != 'darwin':
            self.skipTest('macOS-specific process tree')
        polls = iter([{101, 102}, set()])
        with patch.object(desktop_services, '_mac_running_codex_apps', return_value={'Codex'}), \
             patch.object(desktop_services, '_mac_codex_pids', side_effect=lambda: next(polls, set())), \
             patch('subprocess.run') as run:
            prefer = desktop_services.stop_codex_desktop(timeout=2)
        self.assertEqual(prefer, 'Codex')
        commands = [call.args[0] for call in run.call_args_list]
        self.assertIn(['osascript', '-e', 'quit app "Codex"'], commands)
        self.assertNotIn(['osascript', '-e', 'quit app "ChatGPT"'], commands)

    def test_macos_start_prefers_the_app_that_was_running(self):
        if sys.platform != 'darwin':
            self.skipTest('macOS-specific app launch')
        with patch('subprocess.run', return_value=type('R', (), {'returncode': 0})()) as run:
            self.assertTrue(desktop_services.start_codex_desktop(prefer='Codex'))
        self.assertEqual(run.call_args.args[0], ['open', '-a', 'Codex'])

    def test_restart_stops_before_starting(self):
        events = []
        with patch.object(desktop_services, 'stop_codex_desktop',
                          side_effect=lambda timeout=8: events.append('stop') or 'ChatGPT'), \
             patch.object(desktop_services, 'start_codex_desktop',
                          side_effect=lambda prefer=None: events.append(('start', prefer)) or True):
            self.assertTrue(desktop_services.restart_codex_desktop())
        self.assertEqual(events, ['stop', ('start', 'ChatGPT')])


if __name__ == '__main__':
    unittest.main()
