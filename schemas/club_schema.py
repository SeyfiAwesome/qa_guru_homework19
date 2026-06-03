club_list_schema = {
    "type": "object",
    "properties": {
        "count": {"type": "integer"},
        "next": {"type": ["string", "null"]},
        "previous": {"type": ["string", "null"]},
        "results": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "id": {"type": "integer"},
                    "bookTitle": {"type": "string"},
                    "bookAuthors": {"type": "string"},
                    "publicationYear": {"type": "integer"},
                    "created": {"type": "string"},
                    "updated": {"type": "string"},
                    "users": {"type": "array"}
                },
                "required": ["id", "bookTitle", "bookAuthors", "publicationYear"]
            }
        }
    }
}