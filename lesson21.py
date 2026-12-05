'''
File I/O
Text file : source code, 메모장에서 읽고 쓸 수 있는 파일.
Binary file : Text file형식이 아닌 모든 파일 형식, image file,HWP..

Open Mode :
1. r: read, file을 읽기 모드로 연다. 지정한 파일이 없으면 에러 발생.
2. w: write, file을 쓰기(저장)모드로 연다. 항상 새파일로 만든다.
3. a: append, file에 데이터를 추가(저장)하는 모드로 연다. 파일이 있으면 a mode, 없으면 w 모드로 연다. 

t: text file
b: binary file
'''
from PIL import Image

def write_text_file(filename:str, text:list[str]):
    with open(filename, 'wt', encoding= 'utf-8') as f:
        for s in text:
            s += '\n'
            f.write(s)

    print('저장완료')

    # f.close()
    # 파일을 열었으면 반드시 닫아주어야한다. with ~ for문은 자동으로 닫힌다.

def read_text_file(filename:str):
    # 파일로 부터 텍스트를 읽어서 콘솔화면에 출력하기
    with open(filename, 'rt', encoding='utf-8') as f:
        size = 8
        while True:
            txt = f.readline()
            if txt =='':
                break
            print(txt, end='')

def copy_file(source:str, dest:str):
    with open(source, 'rb') as fs:
        with open(dest, 'wb') as fd:
            buf_size = 4096  # 4kb
            while True:
                bin = fs.read(buf_size)
                if not bin:
                    break
                fd.write(bin)
    
    print('파일복사 완료')




if __name__ == '__main__':
    li_text = []
    # while True:
    #     txt = input('저장할 문자열을 입력하세요(x를 입력하면 종료)>>>')
    #     if txt == 'x' or 'X':
    #         break

    #     li_text.append(txt)
    # write_text_file('text.txt', li_text)
    im = Image.open('iu.webp')
    im.show()