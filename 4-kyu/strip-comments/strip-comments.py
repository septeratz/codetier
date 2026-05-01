def strip_comments(strng, markers):
    strlist = strng.split('\n')
    for i in range(len(strlist)):
        for j in markers:
            stripout = strlist[i].split(j)
            if stripout[0] != strlist[i]:
                strlist[i] = stripout[0].rstrip()
    strout = "\n".join(strlist)
    return strout
    