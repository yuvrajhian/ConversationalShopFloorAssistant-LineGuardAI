
def confidence(contexts):
    n=len(' '.join(contexts))
    if n>500:return 'HIGH'
    if n>150:return 'MEDIUM'
    return 'LOW'
