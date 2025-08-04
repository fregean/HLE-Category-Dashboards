"""
HLE Category Dashboards Package

This package contains interactive Dash dashboards for analyzing
Humanity's Last Exam dataset by different academic categories.
"""

__version__ = "1.0.0"
__author__ = "HLE Analytics Team"

# Category mappings
CATEGORIES = {
    "Math": "数学",
    "Biology/Medicine": "生物学・医学",
    "Chemistry": "化学",
    "Computer Science/AI": "コンピュータサイエンス・AI",
    "Engineering": "工学",
    "Humanities/Social Science": "人文・社会科学",
    "Other": "その他",
    "Physics": "物理学"
}

DASHBOARD_PORTS = {
    "Math": 8058,
    "Biology/Medicine": 8051,
    "Chemistry": 8052,
    "Computer Science/AI": 8053,
    "Engineering": 8054,
    "Humanities/Social Science": 8055,
    "Other": 8056,
    "Physics": 8057
}