def select_fields(candidate_dict, config):

    selected = config["selected_fields"]
    final_output = {}
    for field in selected:
        value = candidate_dict.get(field)
        if value in [None, [], ""]:
            if config["on_missing"] is None:
                final_output[field] = None
            else:
                final_output[field] = config["on_missing"]
        else:
            final_output[field] = value

    return final_output