def is_it_insert_next(current_weight:int,adding_weight:int,maximum_weight:int) -> bool,int:
    if maximum_weight < current_weight + adding_weight:
        return False , current_weight + adding_weight
    return True,current_weight + adding_weight




def solve(args:list[int,int]):

    if args == None:
        return "잘못되었습니다."
    
    items:list[dict] = []

    # n : 가방에 넣을수 있는 개수
    # k : 최대 무게

    n,k = args[0]

    i=0
    for w,v in args[1:]:
        temp_dict = {"index":i,"weight":w,"value":v}
        items.append(temp_dict)
        i+=1
    
    for item in items:
        print(item)

    # 모두 다 리스트(딕셔너리)에 넣었다.
    # items = [item]
    # item = {"index","weight","value"}

    


if __name__== "__main__":
    example = []
    example.append((4,7))
    example.append((6,13))
    example.append((4,8))
    example.append((3,6))
    example.append((5,12))
    result = solve(example)

    # print(result)
