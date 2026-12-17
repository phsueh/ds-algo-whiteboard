# practice exercises from 30 Days Of Python by Asabeneh Yetayeh

# does_exist = 'item' in list
# find_index = list.index(item) use the .index() method

Autumn = ['September', 'October', 'November']
Winter = ['December', 'January', 'February']
Spring = ['March', 'April', 'May']
Summer = ['June', 'July', 'August']

def find_season():
    while True: 
        try:
            month = input("which month: ")
            if month in Autumn:
                print("Autumn")
                break
            elif month in Winter: 
                print('Winter')
                break
            elif month in Spring: 
                print('Spring')
                break
            elif month in Summer: 
                print('Summer')
                break
            else:
                print('enter a valid month')
                continue
        except ValueError:
            print('provide valid month')

fruits  = []

def fruit():
    while True:
        try:
            fruit = input('add a fruit to the list: ')
            if fruit == 'done':
                break
            elif fruit in fruits: 
                print('fruit already in list')
                continue
            else:
                fruits.append(fruit)
                print(fruits)
                continue
        except ValueError:
            print('add a fruit')


person={
    'first_name': 'Asabeneh',
    'last_name': 'Yetayeh',
    'age': 25,
    'country': 'Finland',
    'is_married': True,
    'skills': ['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address': {
        'street': 'Space street',
        'zipcode': '02210'
    }
}

#  * Check if the person dictionary has skills key, if so print out the middle skill in the skills list.
def find_skill():
    if 'skills' in person:
        skills = person['skills']
        print(skills[len(skills) % 2])
    else:
        print('they have not skills listed')

    
#  * Check if the person dictionary has skills key, if so check if the person has 'Python' skill and print out the result.
def find_python_skill(): 
    if 'skills' in person and 'Python' in person['skills']:
        print(person['skills'])
    else: 
        print('they do not have pytho listed as a skill')
#  * If a person skills has only JavaScript and React, print('He is a front end developer'), if the person skills has Node, Python, MongoDB, print('He is a backend developer'), if the person skills has React, Node and MongoDB, Print('He is a fullstack developer'), else print('unknown title') - for more accurate results more conditions can be nested!
#  * If the person is married and if he lives in Finland, print the information in the following format:



if __name__ == "__main__":
    # fruit()
    # find_season()
    # find_skill()
    find_python_skill()