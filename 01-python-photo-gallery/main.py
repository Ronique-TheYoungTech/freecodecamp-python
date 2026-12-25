# Python program to display a photo gallery in the terminal
print('Welcome to my Python Photo Gallery')

person_face = '(^_^)'
person_arms = '>-|-<'
person_legs = '_/ \_'

frame = '||'

cat_top = '(\'.\')__/'
cat_bottom = '    //\\\\'

# People photo
print(frame + '=============' + frame)
print(frame, person_face, person_face, frame)
print(frame, person_arms, person_arms, frame)
print(frame, person_legs, person_legs, frame)
print(frame + '=============' + frame)

# Cat photo
print(frame + '==========' + frame)
print(frame, cat_top, frame)
print(frame, cat_bottom, frame)
print(frame + '==========' + frame)
