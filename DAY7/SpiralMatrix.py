#Leetcode 54
def spiral_order(matrix,m,n):
    top=0
    bottom=m-1
    right=n-1
    left=0

    while top<=bottom and left<=right:
        #first row
        for i in range(left,right+1):
            print(matrix[top][i],end=" ")
        top+=1
        #right column
        for i in range(top,bottom+1):
            print(matrix[i][right],end=" ")
        right-=1
        #bottom row
        if top<=bottom:
            for i in range(right,left-1,-1):
                print(matrix[bottom][i],end=" ")
            bottom-=1
        #print 4 and 5
        if left<=right:
            for i in range(bottom,top-1,-1):
                print(matrix[i][left],end=" ")
            left=left+1

#Main
matrix=[[1,2,3],[4,5,6],[7,8,9]]
print(spiral_order(matrix,3,3))
#to remove none append the values to another matrix