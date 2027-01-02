import unittest

from slideshow import render_slideshow


class SlideshowTest(unittest.TestCase):
    def test_hidden_without_pictures(self):
        self.assertEqual(render_slideshow([]), '')

    def test_one_picture_has_no_controls(self):
        page = render_slideshow([{'image': 'a.jpg', 'alt': 'The lab'}])
        self.assertIn('src="assets/images/slides/a.jpg" alt="The lab"', page)
        self.assertNotIn('slide-controls', page)

    def test_several_pictures(self):
        page = render_slideshow([{'image': 'a.jpg', 'alt': 'One'}, {'image': 'b.jpg', 'alt': 'Say "hi"'}])
        self.assertEqual(page.count('class="slide-dot"'), 2)
        self.assertEqual(page.count('is-current'), 1)
        self.assertIn('alt="Say &quot;hi&quot;"', page)


if __name__ == '__main__':
    unittest.main()
