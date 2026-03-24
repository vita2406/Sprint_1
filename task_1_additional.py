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

def remove_duplicates_with_priority(tickets_dict):
    processed_tickets = {k: list(v) for k, v in tickets_dict.items()}
    sorted_keys = sorted(processed_tickets.keys())
    seen_tickets = set()

    for key in sorted_keys:
        current_list = processed_tickets[key]
        unique_for_this_level = []
        for ticket in current_list:
            if ticket not in seen_tickets:
                unique_for_this_level.append(ticket)
        
        processed_tickets[key] = unique_for_this_level
        
        seen_tickets.update(unique_for_this_level)
        
        
        processed_tickets[key] = list(set(processed_tickets[key]))
        seen_tickets.update(processed_tickets[key])


    return processed_tickets

def link_criticality_to_unique_tickets(bug_types_dict, tickets_by_criticality_dict):
    final_tickets_by_type = {}
    for criticality_number in sorted(bug_types_dict.keys()):
        type_name = bug_types_dict[criticality_number]
        unique_tickets_for_level = tickets_by_criticality_dict.get(criticality_number, [])
        final_tickets_by_type[type_name] = unique_tickets_for_level
        
    return final_tickets_by_type
cleaned_tickets = remove_duplicates_with_priority(tickets)
tickets_by_type = link_criticality_to_unique_tickets(types, cleaned_tickets)

print(tickets_by_type)       