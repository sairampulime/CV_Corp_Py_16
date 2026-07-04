#What happens if you call a function with fewer arguments than parameters? Try it and
#note the error
def describe_pet(animal, name):
    return print(f"My {animal} is named {name}")
describe_pet("dog")