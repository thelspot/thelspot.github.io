TARGET={'urgent':60,'high':240,'normal':1440}
def priority(issue):
    return {'security':'urgent','billing_failure':'high'}.get(issue,'normal')
def may_edit(role):
    return role in ('agent','admin')
def sla_met(level, minutes):
    if minutes is None: return None
    if level not in TARGET or minutes < 0: raise ValueError('invalid input')
    return minutes <= TARGET[level]
def transition(state, next_state, role):
    allowed={'new':['triaged'],'triaged':['in_progress'],'in_progress':['resolved'],'resolved':['closed'],'closed':['triaged']}
    return may_edit(role) and next_state in allowed.get(state, [])
