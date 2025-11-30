def individual_data(item):
    return {
        "id": str(item['_id']),
        "title": item['title'],
        "description": item['description'],
        "status": item['is_completed'],
    }

def all_data(items):
    return [individual_data(item) for item in items]