def solution(participant, completion):
    answer = {}
    for name in participant: # 참가자 이름별 인원 세기
        answer[name] = answer.get(name, 0) +1
    for name in completion:  # 완주자 빼버리기
        answer[name] -= 1
    for name, completion in answer.items(): # 완주 못한사람
        if completion > 0:
            return name

        
# items은 딕셔너리 키와 값을 짝으로 하나씩 꺼내줌
# item으로 작성해서 계속 오류떴었음.