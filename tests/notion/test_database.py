from ..context import notion


def test_record_retrieved_for_page(database: notion.Database) -> None:
    expected = {
        'In Other DB': '../Database%201%2079a86fc9f2854192989251cab55b0d05/Record%201%207ca9c60c93734e1fa1a66d5826a81703.csv',
        'Date': 'April 6, 2023',
        'Text': 'Text for record 1',
        'Select': 'Option 1',
        'Multi-select': 'Option 1',
    }

    assert database.record_for_page('Record 1') == expected


def test_title_removes_notion_id(database: notion.Database) -> None:
    assert database.title == 'Database 2'
