## Manual version
def sort_dict_list(data, key):
   return sorted(data, key=lambda x: x[key]) ## key is a variable

## Example usage
items = [
     {"name": "Alice", "age": 25},
     {"name": "Charlie", "age": 30},
     {"name": "Bob", "age": 20},
     {"name": "June", "age": 24},
     {"name": "Frank", "age": 35},
     {"name": "Pius", "age": 23}
 ]
print(sort_dict_list(items, "name"))


## AI-Suggested (Copilot-like) Version:
lst = [
      {"name": "Alice", "age": 25},
      {"name": "Charlie", "age": 30},
      {"name": "Bob", "age": 20},
      {"name": "June", "age": 24},
      {"name": "Frank", "age": 35},
      {"name": "Pius", "age": 23}
    ]

key="age"

def sort_by_key(lst, key):

    try:
        return sorted(lst, key=lambda d: d.get(key, 0))
    except Exception as e:
        print(f"Error: {e}")
        return lst
    
print(sort_by_key(lst, key))

