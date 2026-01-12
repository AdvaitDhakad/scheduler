import pandas as pd
from scheduler import Scheduler
from machine import Machine
from stock import Stock

Stock = Stock()
machines = Machine.load_machines_from_csv('machines.csv')

if __name__ == "__main__":
    demand = pd.read_csv('demand.csv')
    print(demand)
    print(Stock.resoruce_stock)
    days = 8
    scheduler = Scheduler(machines, Stock, demand, days)
    # print("machines:", [machine.capabilities for machine in machines])
    # print(scheduler.check_compatibile_machine_and_resource_availibility(machines[0], scheduler.get_required_resources_for_fg('fg1'), 'fg1'))
    scheduler.schedule()
    print("Finished Goods Stock:", Stock.finished_good)
    # print("Resource Stock:", Stock.resoruce_stock)
    print("Schedule Log:", scheduler.schedule_log)
    # print(scheduler.check_demand_remaining())
    scheduler.schedule_log.to_csv('updated_demand.csv', index=False)