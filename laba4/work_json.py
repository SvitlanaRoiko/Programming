def json_example():
    import json
    person = {"ім'я": "Олена", "вік": 20}
    return json.dumps(person, ensure_ascii=False)