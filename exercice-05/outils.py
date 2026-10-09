#1
def conversion(ph):
    return int(ph)

#2
#2.1
def moyenne(note):
    return sum(note) / len(note)
#2.2
def mention(moyenne):
    if moyenne >= 16:
        return "Très bien"
    elif moyenne >= 14:
        return "Bien"
    elif moyenne >= 12:
        return "Assez bien"
    elif moyenne >= 10:
        return "Passable"
    else:
        return "Insuffisant"

