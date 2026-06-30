def select_fields(candidate_dict, config):

    selected = config["selected_fields"]
    final_output = {}
    for field in selected:
        value = candidate_dict.get(field)
        if value in [None, [], ""]:
            final_output[field] = config["on_missing"]
        else:
            final_output[field] = value
            
    if config["include_provenance"]:
        final_output["provenance"] = candidate_dict.get("provenance")

    if config["include_confidence"]:
        final_output["overall_confidence"] = candidate_dict.get("overall_confidence")

    return final_output