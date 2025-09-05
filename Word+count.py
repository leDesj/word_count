"""
Charles Bertrand
Groupe 404
"""


def count_word(ecole):
    word_list = ecole.split()
    return len(word_list)


num = count_word('je suis au college de montreal')
print(f'le nombre de mots dans je suis au college de montreal est: {num}')
