review_detail_schema = {
    "type": "object",
    "properties": {
        "id": {"type": "integer"},
        "club": {"type": "integer"},
        "review": {"type": "string"},
        "readPages": {"type": "integer"},
        "created": {"type": "string"},
        "user": {
            "type": "object",
            "properties": {
                "id": {"type": "integer"},
                "username": {"type": "string"}
            }
        }
    },
    "required": ["id", "club", "review", "readPages", "user"]
}