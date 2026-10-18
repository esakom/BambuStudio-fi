"""Regression checks for mistakes that can break localization at runtime."""
import unittest

from catalog import structural


class StructuralValidation(unittest.TestCase):
    def test_printf_arguments_cannot_disappear_or_change_type_or_order(self):
        for source, target in [('Value %s', 'Arvo'), ('Value %d', 'Arvo %s'),
                               ('%s %d', '%d %s'), ('%.2f', '%f'),
                               ('%1$s %2$d', '%1$s %2$s'), ('%%', '%')]:
            with self.subTest(source=source, target=target):
                self.assertIn('format-tokens', structural(source, target))

    def test_template_and_boost_arguments_are_preserved(self):
        for token in ('%1%', '%2%', '{}', '{name}', '{{count}}', '{0:.2f}', '% s', '%zu'):
            self.assertEqual([], structural('Value ' + token, 'Arvo ' + token))
            self.assertIn('format-tokens', structural('Value ' + token, 'Arvo'))

    def test_percentages_are_not_printf(self):
        self.assertEqual([], structural('100% of the surface', '100 % pinnasta'))
        self.assertEqual([], structural('94% if measured', '94 %, jos mitattu'))
        self.assertEqual([], structural('100% fully solid', '100 % umpinainen'))
        self.assertIn('format-tokens', structural('%sError', 'Virhe'))

    def test_markup_link_and_newline_protection(self):
        self.assertIn('markup', structural('<b>Warning</b>', 'Varoitus'))
        self.assertIn('markup', structural('<a href="x">Open</a>', '<a href="y">Avaa</a>'))
        self.assertIn('links', structural('https://example.org/a', 'https://example.org/b'))
        self.assertEqual([], structural('Visit https://example.org/ now.', 'Käy osoitteessa https://example.org/.'))
        self.assertIn('newlines', structural('A\nB', 'A B'))
        self.assertIn('tabs', structural('A\tB', 'A B'))

    def test_accelerators_and_entities(self):
        self.assertEqual([], structural('&Open', '&Avaa'))
        self.assertIn('accelerators', structural('&Open', 'Avaa'))
        self.assertEqual([], structural('A &gt; B && C', 'A &gt; B && C'))
        self.assertEqual([], structural('simulation & optimization', 'simulointi ja optimointi'))
        self.assertEqual([], structural('filament&process presets', 'filamentti- ja prosessiesiasetukset'))


if __name__ == '__main__':
    unittest.main()
