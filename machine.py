import csv

class Machine:
    def __init__(self, machine_id: str, capabilities, time_to_complete:int):
        self.machine_id = machine_id
        self.time_in_use = 0
        self.capabilities = capabilities
        self.occupied = 0
        self.time_to_complete = time_to_complete
        
    def is_available(self) -> bool:
        if (self.time_in_use > 0):
            return False
        else:
            return True

    def book_machine(self, t):
        if self.is_available():
            self.time_in_use = t
        else:
            False
    
    def tick_hour(self):
        """Decrement time_in_use by 1 hour, making machine available when it reaches 0"""
        if self.time_in_use > 0:
            self.time_in_use -= 1
    
    @staticmethod
    def load_machines_from_csv(csv_file_path: str):
        """Load machines from CSV file and return a list of Machine objects"""
        machines = []
        
        with open(csv_file_path, 'r') as file:
            csv_reader = csv.DictReader(file)
            
            for row in csv_reader:
                machine_id = row['machine_id']
                # Assuming capabilities are stored as a list in the CSV, e.g., 1,["fg1","fg2"],1
                capabilities = list(row['capabilities'].strip("[]").replace('"', '').split(','))
                machine = Machine(machine_id, capabilities, int(row['time_to_complete']))
                machines.append(machine)
        
        return machines