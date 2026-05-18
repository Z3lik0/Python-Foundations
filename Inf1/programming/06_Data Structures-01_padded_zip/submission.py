def padded_zip(list_of_lists:list, padding = None):
    if not list_of_lists:
        return tuple()
    nb_of_lists = len(list_of_lists)
    max_len = 0
    res = []
    for x in range(nb_of_lists):
        if len(list_of_lists[x]) > max_len:
            max_len += len(list_of_lists[x])

    if not padding:
        for x in range(nb_of_lists):
            res.append(tuple(list_of_lists[x]))

    else:
        for x in range(nb_of_lists):
            pad_need = max_len - len(list_of_lists[x])
            the_padding = padding * pad_need
            new = list_of_lists[x].append(the_padding)
            res.append(tuple(new))

    return tuple(res)