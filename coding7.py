#170p~174p 버블정렬
#버블 정렬은 인접한 두 데이터를 비교하여 서로 교환하는 방식
#마치 물속의 거품(풍선껌)이 위로 떠오르는 것과 같아서
#"버블정렬"이라고 부릅니다

data = [45, 12, 78, 23, 9, 56, 34, 89, 1, 67]
print("정렬 전:", data)

def bubble_sort(arr):
    n = len(arr)

    for i in range(n-1):
        #교환 발생 여부 확인
        swapped = False
        for j in range(n-1-i):

            if arr[j] < arr[j+1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                    # 교환 발생 여부 확인
                swapped = True
        #한번도 교환이 없으면 
        if not swapped:
            break
    return arr

print("정렬 후", bubble_sort(data))


#퀵 정렬(Quick Sirt) 개념
#퀵 정렬은 기준값(Pivot, 피벗) 을 하나 선택한 후
#피벗보다 작은 갑은 왼쪽으로, 큰 값은 오른쪽

def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[0]
    left = []    # 피벗보다 작은 값 저장
    right = []   # 피벗보다 큰 값 저장 

    for x in arr[1:]:
        if x <= pivot:
            left.append(x)
        else:
            right.append(x)
    return   quick_sort(left)+ [pivot] + quick_sort(right)
            #재귀 호출로 왼쪽, 오른쪽 정렬 후 합치기
#정렬할 데이터 10개
data = [45, 12 , 78, 23, 9, 56, 34, 89, 1, 67]
print("정렬 전:", data)
#퀵 정렬 실행
resuit = quick_sort(data)
print("정렬 후:", resuit)