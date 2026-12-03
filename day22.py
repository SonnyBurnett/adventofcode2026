# in the making
from collections import Counter

instructions = "byvryoororyvbvrryrroyoovrrvvorroybryrvorbobyooyyrorvyvvovoboroyoyoyovobovorvyrorbovryvvoryrvyoorvroooyyvyyyrvobbovoyorrroobryovoborvrvyrororbvoryrvyyrrrbborovryvovbyoyryoyyyrobbovrbbyrrvovrooorvoooorovboorbrvbroorvyrbbyoyyyrrbvyyyryvyrovrbrbryrobbvbroovovvyoyyryyvbryvybororooryooyorrrorvyovooyyyryvobrrvyrvvoovoyvobobyvvybryrooryorbvryborbvbooorrrbyobovrroyoovroborrvbyyybbrobbrrvroovvoovororrbbbyoyyobobyryrbryryorvbvorvrvoybrryoorrryrvoooyyoyvrobroyoyvbyyryoryvobyobbyobvvybrrbrvvvorvyrrbyvoorbyyoroorvbyovooorrryborryboorbybybyrbobrorroyrryooyooyborrbbobooroyboroybvrorororrvrrrbooooyobryyvvoroovyboyrrbyyoyvyooborovrrvboobovryovovbrvororoobobbryorrybboborryyoryryrvrryoyobryrybbrobryryrrovyyryvvoorboroyrroyboovovorryrybboybooyboobboyrrrrooyrorvyrrvyrvvoooovrvrrbrobbryoyrrrvvorryorrrrvorbyyoobrrvrboobvoyoyrbooryrbvbrobvoyyyovyoorvvvyovroobryorvbborvyoyrryyorrvoboyooyobvbryorryrvbyororryrvyyobvrroroorroovryryvbyvroyyyvoyoyryoryoyrbrvryyvboyyorvrrovorryovbryoobboyryrrbvrbybbbooobbvobbrvyyovry"
list_of_waypoints = ""
for x in range(len(instructions)):
    list_of_waypoints += "roygbv"

order = "rvbgyo"
def forward_distance(a, b):
    #return (order.index(b) - order.index(a)) % len(order)
    return (order.index(b) - order.index(a)) % len(order) or len(order)

instructions0 = "rybryb" #rrbbyy r-r r-r r-b b-b b-y y-y = 6 + 6 + 4 + 6 + 2 + 6 = 32
instructions1 = "vrvbvg" # rvvvbg
instructions2 = "groovyyoyo" #rvgyyyoooo
instructions3 = "roygbvroygbvroygbv"

jump_list =""
counter = 0
counts = Counter(instructions0)
for c in "roygbv": #rvbgyo
    print(c, counts[c])
    counter = + counts[c] * 6

text = instructions1

rank = {ch: i for i, ch in enumerate(order)}
result = "".join(sorted(text, key=rank.get))
print(result)

