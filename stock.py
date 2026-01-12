import json
import csv
import random
import pandas as pd

class Stock:
    def __init__(self, file_path:str="stock.json", csv_path:str="stock.csv"):
        self.file_path = file_path
        self.csv_path = csv_path
        self.finished_good = {"fg1":0,"fg2":0,"fg3":0}
        self.resoruce_stock = self.load_stock_data()
        self.load_stock_csv()
        self.deliverd_items = []
        
        
    def load_stock_data(self):
        try:
            with open(self.file_path,"r") as f:
                return json.load(f)
        except FileNotFoundError:
            print("Stocks.json is not being read")
            return {}
    
    def load_stock_csv(self):
        try:
            df = pd.read_csv(self.csv_path)
            print("CSV DataFrame:")
            print(df)
            print("Columns:", df.columns.tolist())
            
            for index, row in df.iterrows():
                resource_names_str = str(row['resource_name']).strip()
                resource_qtys_str = str(row['resource_qty']).strip()
                fg_names_str = str(row['fg_name']).strip()
                fg_qtys_str = str(row['fg_qty']).strip()
                
                if resource_names_str and resource_qtys_str and resource_names_str != 'nan':
                    # Convert the format [R1,R2,R3] to proper JSON format ["R1","R2","R3"]
                    resource_names_str = resource_names_str.replace('[', '["').replace(']', '"]').replace(',', '","')
                    resource_qtys_str = resource_qtys_str  # Numbers don't need quotes
                    
                    print(f"Parsing resource names: {resource_names_str}")
                    print(f"Parsing resource quantities: {resource_qtys_str}")
                    
                    try:
                        resource_names = json.loads(resource_names_str)
                        resource_qtys = json.loads(resource_qtys_str)

                        # Map each resource name to its corresponding quantity
                        print(f"Mapping {len(resource_names)} resources to quantities")
                        for i, resource_name in enumerate(resource_names):
                            if resource_name in self.resoruce_stock and i < len(resource_qtys):
                                print(f"Setting {resource_name}: {resource_qtys[i]} units")
                                self.resoruce_stock[resource_name]['stock_qty'] = resource_qtys[i]
                            else:
                                print(f"Resource {resource_name} not found in stock or index out of range")
                    except json.JSONDecodeError as je:
                        print(f"JSON decode error for resources: {je}")
                
                if fg_names_str and fg_qtys_str and fg_names_str != 'nan':
                    # Convert the format [fg1,fg2,fg3] to proper JSON format ["fg1","fg2","fg3"]
                    fg_names_str = fg_names_str.replace('[', '["').replace(']', '"]').replace(',', '","')
                    fg_qtys_str = fg_qtys_str  # Numbers don't need quotes
                    
                    print(f"Parsing FG names: {fg_names_str}")
                    print(f"Parsing FG quantities: {fg_qtys_str}")
                    
                    try:
                        fg_names = json.loads(fg_names_str)
                        fg_qtys = json.loads(fg_qtys_str)
                        
                        # Map each finished good name to its corresponding quantity
                        print(f"Mapping {len(fg_names)} finished goods to quantities")
                        for i, fg_name in enumerate(fg_names):
                            if fg_name in self.finished_good and i < len(fg_qtys):
                                print(f"Setting {fg_name}: {fg_qtys[i]} units")
                                self.finished_good[fg_name] = fg_qtys[i]
                            else:
                                print(f"Finished good {fg_name} not found or index out of range")
                    except json.JSONDecodeError as je:
                        print(f"JSON decode error for finished goods: {je}")
                            
        except FileNotFoundError:
            print("stock.csv is not being read or does not exist")
            try:
                with open("stock.csv", 'w', newline='') as f:
                    writer = csv.writer(f)
                    writer.writerow(['day', 'resource_name', 'resource_qty', 'fg_name', 'fg_qty'])
                    writer.writerow([1, '[R1,R2,R3,R4,R5,R6,R7,R8]', '[1000,1000,1000,1000,1000,1000,1000,1000]', '[fg1,fg2,fg3]', '[0,0,0]'])
                    self.load_stock_csv()
            except Exception:
                print("Error creating stock.csv file")
        except Exception as e:
            print(f"Error reading stock.csv: {e}")
    
    def read_transit_csv(self):   
        with open("transit.csv",'r') as f:
            reader = csv.DictReader(f)
            for row in reader:
                resource_name = row['resource_name'].strip()
                qty =  int(row['transit_qty'])
                eod = int(row['arrival_day'])
            
                if resource_name not in self.resoruce_stock:
                    self.resoruce_stock[resource_name] = {
                        "in_trans_qty":[],
                        "EOA":[],
                        "stock_qty":0
                    }
                self.resoruce_stock[resource_name]["in_trans_qty"].append(qty)
                self.resoruce_stock[resource_name]["EOA"].append(eod)
        
    def new_day_stock_cal(self,day:int):
        for resource_name in self.resoruce_stock:
            while True:
                in_trans = self.resoruce_stock[resource_name]["in_trans_qty"]
                eoa = self.resoruce_stock[resource_name]["EOA"]
                
                if in_trans and eoa[0] <= day:
                    deliverd_qty = in_trans.pop(0)
                    deliverd_day = eoa.pop(0)
                    self.resoruce_stock[resource_name]['stock_qty'] += deliverd_qty
                    self.deliverd_items.append((resource_name,deliverd_day,deliverd_qty))
                    print(resource_name,deliverd_day,deliverd_qty)
                else:
                    break
        
    def reduce_resource_stock(self, resource_name:list):
        for res in resource_name:
            if res in self.resoruce_stock:
                self.resoruce_stock[res]['stock_qty'] -= 2
      
    
if __name__ == "__main__":
    try1 = Stock(file_path="stock.json")
    print(try1.resoruce_stock)
    try1.read_transit_csv()
    print(try1.resoruce_stock)    
#     try1.new_day_stock_cal(5)
#     print(try1.resoruce_stock)
    