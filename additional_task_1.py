types = {
    1: 'Блокирующий',
    2: 'Критический',
    3: 'Значительный',
    4: 'Незначительный',
    5: 'Тривиальный'
}

tickets = {
    1: ['API_45', 'API_76', 'E2E_4'],
    2: ['UI_19', 'API_65', 'API_76', 'E2E_45'],
    3: ['E2E_45', 'API_45', 'E2E_2'],
    4: ['E2E_9', 'API_76'],
    5: ['E2E_2', 'API_61']
}

def remove_duplicates(tickets_map):
    unique_tickets = []
    for tickets_list in tickets_map.values():
        for ticket in tickets_list.copy():
            if ticket not in unique_tickets:
                unique_tickets.append(ticket)
            else:
                tickets_list.remove(ticket)

def link_tickets_by_type(types_map, tickets_map):
    tickets_by_type_map = {}
    for type_key in tickets_map.keys():
        tickets_by_type_map[types_map[type_key]] = tickets_map[type_key]
    return tickets_by_type_map

remove_duplicates(tickets)
tickets_by_type = link_tickets_by_type(types, tickets)
print(tickets_by_type)