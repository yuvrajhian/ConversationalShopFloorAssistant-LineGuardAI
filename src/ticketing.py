
from datetime import datetime
def create_ticket(machine,issue):
    return {'id':f'TKT-{datetime.now().strftime("%H%M%S")}',
            'machine':machine,'issue':issue}
