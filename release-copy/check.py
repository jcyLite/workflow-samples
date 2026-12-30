"""Model a frozen release manifest with an editable draft and separate runtime inputs."""
from copy import deepcopy
import json
import unittest


def freeze(draft):
    # The fixture accepts a JSON-compatible dictionary. Only these two fields belong to the release.
    return json.dumps({k: draft[k] for k in ('steps', 'packages')}, sort_keys=True)


def preview(snapshot, tenant):
    release = json.loads(snapshot)
    return release['steps'][0]['verb'], release['packages']['store'], tenant['label']


class ReleaseTest(unittest.TestCase):
    def test_release(self):
        draft = {'steps': [{'verb': 'check'}], 'packages': {'store': '1.4'}, 'notes': 'draft only'}
        tenant = {'label': 'East'}
        shallow = draft.copy()
        first = freeze(draft)
        before = deepcopy(draft)
        draft['steps'][0]['verb'] = 'publish'
        draft['packages']['store'] = '1.5'
        self.assertNotEqual(shallow['steps'], before['steps'])
        self.assertEqual(shallow['packages']['store'], '1.5')
        print('Shallow copy changed with draft:', shallow['steps'][0]['verb'], shallow['packages']['store'])
        self.assertNotIn('notes', json.loads(first))
        self.assertEqual(preview(first, tenant), ('check', '1.4', 'East'))
        second = freeze(draft)
        tenant['label'] = 'West'
        self.assertEqual(preview(first, tenant), ('check', '1.4', 'West'))
        self.assertEqual(preview(second, tenant), ('publish', '1.5', 'West'))
        print('First release:', preview(first, tenant))
        print('Next release:', preview(second, tenant))


if __name__ == '__main__':
    unittest.main()
