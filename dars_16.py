def str_counter(word):
    result = {}
    for s in word:
         result [len(s)] = s
    return result

print(str_counter(["shaftoli","olma","nok"]))

def merge_list(l1,l2):
    return dict(zip(l1,l2))

print(merge_list(["a","b","c"],[1,2,3]))

contacts={}

def add_contact(name,phone):
    contacts[name]=phone

def update_contact(name,phone):
    contacts[name]=phone

def delete_contact(name):
    contacts.pop(name,None)

def search_contact(name):
    return contacts.get(name,"Topilmadi")

add_contact("Ali","+998901112233")
add_contact("Vali","+998909998877")

print(search_contact("Ali"))
update_contact("Ali","+998900000000")
delete_contact("Vali")

def str_counter(strs):
     int(contacts)

def counter_dict(nums):
    result = {}
    for n in nums:
        if n in result:
             result[n] +=1
        else:
             result[n] =1

    return result

print(counter_dict([2,1,1,1,]))

def max_ball_students(talabalar):
    sorted_students = sorted(talabalar.items(), key=lambda x: x[1], reverse=True)
    top_two=dict(sorted_students[:2])
    return top_two
print(max_ball_students({"Akmal":64,"Tohir":55,"Nodir":76,"Zafar":80}))





