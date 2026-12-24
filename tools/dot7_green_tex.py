"""Texture đợt 7: quả xanh và món chấm muối."""
from dot5_overworld_tex import *
GG = {'o': '2c4a1a', 'd': '4a7a28', 'm': '6a9e38', 'l': '8cc04e', 'w': 'cfe89a', 'b': '4d3a1c', 'k': '2c5a26', 'g': '4f9a3c'}
save(art(['................', '.......b........', '.......bkgk.....', '......obbggk....', '.....olmbo......', '.....ollmdo.....', '....olwlmmdo....', '...olwllmmmdo...', '..olllllmmmmdo..', '..ollllmmmmmdo..', '..olllmmmmmddo..', '..odmmmmmmmddo..', '...oddmmmmddo...', '....ooddddoo....', '......oooo......', '................'], GG), 'item/green_guava')
JF = {**GG, 'o': '34481a', 'd': '56732a', 'm': '7a9a3a', 'l': '9fbe54', 'w': 'c8dc84'}
save(art(['.......bb.......', '.......bb.......', '.....oobboo.....', '....olmlmldo....', '...olwmlmldmo...', '...olmwmlmdmo...', '..olwlmlmlmddo..', '..olmlwmlmdmdo..', '..olwmlmlmlddo..', '..odmlmlmlmddo..', '..odlmlmlmddmo..', '...odmlmlmddo...', '...oddmlmdmdo...', '....odddmddo....', '.....oooooo.....', '................'], JF), 'item/young_jackfruit')
# Đĩa quả xanh cắt miếng, chén muối ở góc
SL = {'g': '4f8a30', 'l': 'a8d06a', 'w': 'eef6cc', 'v': 'd2e8a0', 'c': 'e8e2d4', 'k': 'a79f8e'}
def dish(salt):
    return on_plate(['', '....ggg.........', '...gwwwg..ggg...', '..gwvvwlggwwwg..', '..gwvwlggwvvwlg.', '...gllg.gwvwlg..', '....ggg..gllg...', '..kccck...ggg...', '.kabababk.gwwg..', '.kbabbabkgwvvwg.', '.kababbakgwvwlg.', '..kccck...glg...'], {**SL, **salt})
save(dish({'a': 'f4f0e6', 'b': '4a4038'}), 'item/green_fruit_with_pepper_salt')
save(dish({'a': 'f6d8c8', 'b': 'd8361e'}), 'item/green_fruit_with_chili_salt')
save(bowl(['7fae4a', 'a8d06a', 'd2e8a0', 'eef6cc'], 31, [(5, 'd98f78'), (4, '3f8a37'), (3, 'd8361e')]), 'item/green_fruit_salad')
save(bowl(['c8b070', 'dfcb90', 'efe2b4', 'f8f0d0'], 32, [(5, 'd98f78'), (5, '3f8a37'), (4, 'b8864a'), (2, 'd8361e')]), 'item/young_jackfruit_salad')
