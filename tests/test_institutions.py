import unittest

from institutions import link_institutions

SITES = {'UNC Charlotte': 'https://a.example/', 'Brooklyn College': 'https://b.example/', 'CUNY': 'https://c.example/'}


class InstitutionTests(unittest.TestCase):
    def test_links_names_in_text(self):
        result = link_institutions('<p>Brooklyn College, CUNY</p>', SITES)
        self.assertEqual(result, '<p><a class="school" href="https://b.example/">Brooklyn College</a>, <a class="school" href="https://c.example/">CUNY</a></p>')

    def test_leaves_links_titles_and_attributes_alone(self):
        for body in ('<a href="x">Inside UNC Charlotte</a>', '<h3>UNC Charlotte</h3>', '<img alt="CUNY">', '<pre>CUNY</pre>'):
            self.assertEqual(link_institutions(body, SITES), body)


if __name__ == '__main__':
    unittest.main()
