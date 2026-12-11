import json


def hints_db(filepath):
    """
    Primary Author: Alana Burgos
    
    Techniques: use of json.dumps(), json.loads(), json.dump(), or json.load(), 
    with statements
    
    Reads the data file and creates database of building names 
    and hints that correspond to them. 
        
    Args:
        filepath(str): path to file that contains building names and hints 
            
            
    Returns: 
        dict: maps each building name to a list of 5 hints
        
    """
        
    
    with open(filepath, "r", encoding="utf-8") as f:
        data = json.load(f)
        validate_data(data)
        
    return {entry["name"]: entry["clues"] for entry in data}

def validate_data(data):
    """
    Primary Author: Alana Burgos
        
    Reads through the list of dictionaries and verifies that all 
    entries are valid 
    
    Args:
        data(list): list of dictionaries holding building name and hints
        
    Throws:
        Value Error: if arg is not a list, if each entry isnt a dictionary, 
        if the key isnt a str or is empty, the value isnt a list, if each entry
        in the list isnt a str or is empty  

    
    """
    
    if not isinstance(data, list) or not data:
        raise ValueError("data must be a non-empty list")

    for entry in data:

        if not isinstance(entry, dict) or not entry:
            raise ValueError(
                "each entry in the list must be a non-empty dictionary")


        name = entry.get("name")

        if not isinstance(name, str) or not name.strip():
            raise ValueError("name must be a non-empty string")


        clues = entry.get("clues")

        if not isinstance(clues, list) or not clues:
            raise ValueError(f"clues for '{name}' must be a non-empty list")
        
        if len(clues) != 5:
            raise ValueError("must be 5 clues")

        for clue in clues:
            if not isinstance(clue, str) or not clue.strip():
                raise ValueError(
                    f"all clues for '{name}' must be non-empty strings")
            
            
                

                
                 
