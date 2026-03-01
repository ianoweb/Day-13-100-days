# the code runs but occasionally produces an error
# from random import randint
# dice_imgs = ["1", "2", "3", "4", "5", "6",]
# dice_num = randint(1,6)
# print(dice_imgs[dice_num])

# corrected version without the error
from random import randint
dice_imgs = ["1", "2", "3", "4", "5", "6",]
dice_num = randint(0,5)
print(dice_imgs[dice_num])