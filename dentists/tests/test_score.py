import json
import os
import sys
import time
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import ingest_tsbde  # noqa: E402
import score  # noqa: E402
import yelp  # noqa: E402

W = json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "weights.json")))


def board_row(**kw):
    r = {"COUNTY": "DALLAS", "LIC_STA_DESC": "Active", "PRAC_DESC": "Private", "PRAC_TYPES": "GEN"}
    r.update(kw)
    return r


def dentist(**kw):
    d = {"lic_nbr": "1", "first": "Ann", "last": "Lee", "address1": "100 Main St", "city": "Dallas",
         "zip": "75201", "disc_action": "No", "remedial_plans": "No", "type_known": "yes", "lic_orig": "01/01/2000"}
    d.update(kw)
    return d


class Gate(unittest.TestCase):
    def test_keeps_active_private_general(self):
        self.assertTrue(ingest_tsbde.gate(board_row())[0])

    def test_keeps_unstated_type(self):
        self.assertTrue(ingest_tsbde.gate(board_row(PRAC_TYPES=""))[0])

    def test_drops_probation_specialist_other_area(self):
        self.assertFalse(ingest_tsbde.gate(board_row(LIC_STA_DESC="Active/Probate"))[0])
        self.assertFalse(ingest_tsbde.gate(board_row(PRAC_TYPES="ORTH"))[0])
        self.assertFalse(ingest_tsbde.gate(board_row(COUNTY="BEXAR"))[0])
        self.assertTrue(ingest_tsbde.gate(board_row(PRAC_TYPES="GEN,PEDO"))[0])


class Scoring(unittest.TestCase):
    def test_no_data_is_neutral_except_board_record(self):
        v = score.signal_values(dentist(), {}, None, W, 4.5)
        s, cov, _ = score.score(v, W)
        self.assertEqual(cov, 20)          # only the board record is real data
        self.assertEqual(s, 60.0)          # 20 + 0.5 * 80

    def test_discipline_lowers_score(self):
        clean = score.score(score.signal_values(dentist(), {}, None, W, 4.5), W)[0]
        disc = score.score(score.signal_values(dentist(disc_action="Yes"), {}, None, W, 4.5), W)[0]
        self.assertEqual(clean - disc, 20.0)

    def test_few_perfect_reviews_rank_below_many_good_ones(self):
        few = score.signal_values(dentist(), {"zocdoc_rating": "5", "zocdoc_reviews": "3"}, None, W, 4.5)
        many = score.signal_values(dentist(), {"zocdoc_rating": "4.8", "zocdoc_reviews": "300"}, None, W, 4.5)
        self.assertLess(few["rating"], many["rating"])

    def test_pooled_rating_weights_by_count(self):
        m, n = score.pooled_rating({"zocdoc_rating": "5", "zocdoc_reviews": "100"}, {"rating": 3.0, "review_count": 100})
        self.assertEqual((m, n), (4.0, 200))

    def test_review_language_maps_minus_one_to_one(self):
        v = score.signal_values(dentist(), {"review_language": "-1"}, None, W, 4.5)
        self.assertEqual(v["review_language"], 0.0)

    def test_stale_yelp_ignored(self):
        path = os.path.join(os.path.dirname(__file__), "_yelp.json")
        json.dump({"1": {"rating": 5, "review_count": 9, "fetched_at": time.time() - 90000},
                   "2": {"rating": 4, "review_count": 9, "fetched_at": time.time()}}, open(path, "w"))
        try:
            self.assertEqual(list(score.load_yelp(path)), ["2"])
        finally:
            os.remove(path)

    def test_zocdoc_link_falls_back_to_search(self):
        self.assertTrue(score.links(dentist(), {}, None)[0][0] == "Find on Zocdoc")
        url = "https://www.zocdoc.com/dentist/ann-lee-1"
        self.assertEqual(score.links(dentist(), {"zocdoc_url": url}, None)[0], ("Zocdoc", url))


class YelpMatch(unittest.TestCase):
    def test_street_number_and_zip_must_match(self):
        d = dentist()
        self.assertTrue(yelp.same_place(d, {"location": {"address1": "100 Main St Ste 2", "zip_code": "75201"}}))
        self.assertFalse(yelp.same_place(d, {"location": {"address1": "101 Main St", "zip_code": "75201"}}))
        self.assertFalse(yelp.same_place(d, {"location": {"address1": "100 Main St", "zip_code": "75202"}}))

    def test_purge_keeps_id_only(self):
        c = yelp.purge_stale({"1": {"id": "abc", "rating": 4, "fetched_at": time.time() - 90000}})
        self.assertEqual(c, {"1": {"id": "abc"}})


if __name__ == "__main__":
    unittest.main()
