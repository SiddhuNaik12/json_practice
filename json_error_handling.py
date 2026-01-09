import json
filename="sample.json" #change the file name if needed
try:
    #opening json file
    with open(filename,"r") as file:
        data=json.load(file)
    print("valid JSON")
    print("Full data:",data)
    #print all keys and values
    print("\nKeys and values:")
    for key,values in data.items():
        print(key,":",values)
except FileNotFoundError:
    print(f"File '{filename}' not found!")
except json.JSONDecodeError as e:
    print("invalid json format!")
    print("DEtails:",e)
except Exception as e:
    print("Unexpected error:",e)
    
