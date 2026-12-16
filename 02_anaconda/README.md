# 02. Anaconda

프로젝트마다 독립된 "방(가상환경)"을 만들어 주는 관리자. 방끼리는 라이브러리와 버전이 서로 간섭하지 않는다.

## 설치 확인
```bash
conda --version
conda info
python --version
```

## 가상환경
```bash
conda create -n bucheon python=3.11   # 만들기 (과정에서 쓰는 이름: bucheon)
conda activate bucheon                # 들어가기
conda deactivate                      # 나오기
conda env list                        # 목록
conda env remove -n bucheon           # 삭제
```
유지보수: `conda update conda`, `conda clean --all`

## 라이브러리 설치 (환경을 활성화한 상태에서)
```bash
pip install 이름
pip install 이름1 이름2
pip install -r requirements.txt
pip install 이름==1.2.3
pip install --upgrade 이름
pip list
```

## 환경 공유
```bash
conda env export > environment.yml    # 내보내기
conda env create -f environment.yml   # 복원
pip freeze > requirements.txt         # 설치된 목록 저장
pipreqs --force --savepath=requirements.txt .   # 실제 쓰는 것만 추출 (pip install pipreqs)
```
