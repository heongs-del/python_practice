import mymod as mm

from mymod import sum, avg

import random, os, sys, math, datetime, re


# 프로그램의 시작점(Entry Point)

if __name__=='__main__':
    total = mm.sum(2,5,7,8,12,45,7,43)
    avgr = mm.avg(43,67,54, 56,89,23)
    mm.print_values(23, 43, 54, 73, 22, 11)

    print(f'합계: {total}, 평균: {avgr}')
