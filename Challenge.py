def get_most_common_letter(text):
    counter = {}
    for char in text:
        if char.isalpha() == True:
            counter[char] = counter.get(char, 0) + 1 # Get(key, 0) returns 0 if key doesn't exist
    print("Counter before sorting")
    print(counter)
    print ("")
    print("counter with sorted function only")
    print(sorted(counter.items()))
    print ("")
    print("counter with sorted and lambda function")
    print(sorted(counter.items(), key=lambda item: item[1])) # orders list in ascending order by key value
    letter = sorted(counter.items(), key=lambda item: item[1])[-1][0]
    return letter


print(f"""
Running:  get_most_common_letter("the roof, the roof, the roof is on fire!"))
Expected: o
Actual:   {get_most_common_letter("the roof, the roof, the roof is on fire!")}
""")

print(f"""
Running:  get_most_common_letter("!$%@£ ggggggggg hjkl"))
Expected: g
Actual:   {get_most_common_letter("!$%@£ ggggggggg hjkl")}
""")


# First problem: counter function includes space, exclamation mark, comma (return list as .isalpha()?) - corrected with isalpha()
# Second problem: letter variable is assigned from from start of list not end as sorted(counter.items(), key=lambda item: item[1]) returns list in ascending order by key value - see third problem for correction
# Third problem : letter variable with is returning value, not key from final [0][1] - corrected this and problem 2 by changing to [-1][0]


