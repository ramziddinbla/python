def format_date(date_str: str) -> str:
    lst=['yanvar', 'fevral', 'mart', 'aprel', 'may', 'iyun', 'iyul', 'avgust', 'sentabr', 'oktabr', 'noyabr', 'dekabr']
    ls=[]
    ls.append(date_str[:2])
    ls.append(lst[int(date_str[3:5])-1])
    ls.append(date_str[6:])
    return ' '.join(ls)+' yil'
print(format_date('30.08.2025'))