num_hits = 11
tree_health = 10

for num_trials in range(num_hits):
    if tree_health == 0:
        print('no tree to hit.')
    current_trial = num_trials + 1
    tree_health = tree_health - 1 if tree_health > 0 else 0
    print(f'number of trials = {current_trial} | tree_health = {tree_health}')
    if tree_health == 0:
        print('Tree is down.')
