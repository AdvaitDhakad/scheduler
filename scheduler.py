from machine import Machine
from stock import Stock
import pandas as pd
import json

class Scheduler:
    def __init__(self, machines, stock:Stock, demand:pd.DataFrame, days:int):
        self.machines = machines
        self.stock = stock
        self.demand = demand
        self.days = days 
        self.demand_index = 0
        self.schedule_log = pd.DataFrame([[[] for _ in range(0,24)] for _ in range(1,self.days+1)],
                columns=['hour_'+str(i) for i in range(0,24)])


    
    def check_compatibile_machine_and_resource_availibility(self, machine:Machine, resource_req:list, demand_fg:str) -> bool:
        for capability in machine.capabilities:
            if capability == demand_fg:
                # print(f"Machine {machine.machine_id} can produce {demand_fg}")
                # print(f"Checking resource availibility for {resource_req}")
                for res in resource_req:                   
                    if self.stock.resoruce_stock[res]['stock_qty'] <= 0:
                        return False
                return True
                
    def get_required_resources_for_fg(self, fg_name:str) -> list:
        resource_req = []
        try:
            with open("fg.json","r") as f:
                fg_data = json.load(f)
                fg_data = dict(fg_data)
                if fg_name in fg_data:
                    resource_req = fg_data[fg_name]
        except FileNotFoundError:
            print("fg.json file not found")
        return resource_req
       
 
    
    def book_machine_for_demand(self, machine:Machine, demand_fg:str, hours, day):
        machine.book_machine(machine.time_to_complete)
        print(f"Machine {machine.machine_id} booked for {demand_fg} for {machine.time_to_complete} hours at hour {hours} on day {day}")
        self.schedule_log.at[day, 'hour_'+str(hours)].append(f"Machine {machine.machine_id} booked for {demand_fg}")
        for d_i, row in self.demand.iterrows():
            if row['fg_name'] == demand_fg and row['qty'] > 0:
                self.demand.at[d_i, 'qty'] -= 1
                break       
        self.stock.finished_good[demand_fg] += 1
        resource_req = self.get_required_resources_for_fg(demand_fg)
        self.stock.reduce_resource_stock(resource_req)
    
    def schedule(self):
        for day in range(1, self.days + 1):
            print(f"--- Day {day} ---")
            self.stock.new_day_stock_cal(day) 
            for hours in range(0, 24):
                for machine in self.machines:
                    machine.tick_hour()
                # for machine in self.machines:
                #     if self.check_demand_remaining(self.demand_index) and self.demand_index < len(self.demand):
                #         demand_fg = self.demand.at[self.demand_index,'fg_name']
                #         resource_req = self.get_required_resources_for_fg(demand_fg)
                #         while self.check_compatibile_machine_and_resource_availibility(machine, resource_req, demand_fg) and machine.is_available():
                #                 machine.book_machine(machine.time_to_complete)
                #                 print(f"Day {day} Hour {hours}: Machine {machine.machine_id} booked for {demand_fg} for {machine.time_to_complete} hours")
                #                 self.demand.at[self.demand_index, 'qty'] -= 1
                #                 self.stock.finished_good[demand_fg] += 1
                #                 self.stock.reduce_resource_stock(resource_req)                      
                #         self.demand_index += 1
                for machine in self.machines:
                   if machine.is_available():
                       demand_scheduled = False
                       for d_i, row in self.demand.iterrows():
                           demand_fg = row['fg_name']
                           if row['qty'] > 0:
                               resource_req = self.get_required_resources_for_fg(demand_fg)
                               if self.check_compatibile_machine_and_resource_availibility(machine, resource_req, demand_fg):
                                   self.book_machine_for_demand(machine, demand_fg, hours, day)
                                   demand_scheduled = True
                                   break
                       if not demand_scheduled:
                           continue
                
    
                        
                       
                
                
    