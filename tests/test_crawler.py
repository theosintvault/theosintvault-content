from core_crawler import CoreCrawlerEngine, MAX_CONCURRENT_CHECKS, REQUEST_TIMEOUT


def test_crawler_limits_are_bounded():
    assert 1 <= MAX_CONCURRENT_CHECKS <= 50
    assert REQUEST_TIMEOUT > 0


def test_platform_catalog_is_populated():
    platforms = CoreCrawlerEngine()._load_platform_list()
    assert platforms
    assert all(isinstance(entries, dict) for entries in platforms.values())
