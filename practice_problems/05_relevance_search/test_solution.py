import unittest
from .data import DOCUMENTS
from .solution import search_documents


class TestDocumentSearch(unittest.TestCase):
    def test_relevance_order(self):
        page = search_documents(DOCUMENTS, 'pagination', 2)
        self.assertEqual([x['doc_id'] for x in page['items']], ['d2', 'd1'])
        page = search_documents(DOCUMENTS, 'pagination', 2, page['next_cursor'])
        self.assertEqual([x['doc_id'] for x in page['items']], ['d4'])

    def test_term_is_part_of_cursor_context(self):
        cursor = search_documents(DOCUMENTS, 'python', 1)['next_cursor']
        with self.assertRaises(ValueError):
            search_documents(DOCUMENTS, 'pagination', 1, cursor)


if __name__ == '__main__':
    unittest.main()
