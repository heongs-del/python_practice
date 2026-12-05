import mymod연습 as mn
from mymod연습 import sum, avg
import random, os, sys, math, datetime, re

if __name__ == '__main__':
    total = mn.sum(1,2,3,4,5,6,7,8,9,10)
    avgr = mn.avg(2,4,6,8,10)
    mn.print_values(1,3,5,7,9)

    print(f'합계 :{total}, 평균: {avgr}')