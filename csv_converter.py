#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CSV 인코딩 컨버터
한글이 깨지는 CSV 파일을 UTF-8로 변환하는 GUI 애플리케이션
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import pandas as pd
import chardet
from pathlib import Path


class CSVConverter:
    """CSV 인코딩 컨버터 GUI 클래스"""

    # 지원할 인코딩 목록
    ENCODINGS = ['utf-8', 'cp949', 'euc-kr', 'latin1', 'utf-16', 'utf-16-le', 'utf-16-be']

    def __init__(self, root):
        self.root = root
        self.root.title("CSV 인코딩 컨버터")
        self.root.geometry("700x450")

        self.input_file = None
        self.detected_encoding = None
        self.preview_data = {}

        self._setup_ui()

    def _setup_ui(self):
        """UI 구성"""
        # 상단 프레임 - 파일 선택 + 저장 버튼
        top_frame = ttk.Frame(self.root, padding="10")
        top_frame.pack(fill=tk.X)

        ttk.Label(top_frame, text="입력 파일:").pack(side=tk.LEFT)
        self.file_label = ttk.Label(top_frame, text="선택된 파일 없음", relief="sunken", width=40)
        self.file_label.pack(side=tk.LEFT, padx=5)
        ttk.Button(top_frame, text="파일 선택", command=self._select_file).pack(side=tk.LEFT, padx=5)

        self.convert_btn = ttk.Button(top_frame, text="변환 저장",
                                       command=self._convert_and_save, state="disabled")
        self.convert_btn.pack(side=tk.LEFT, padx=5)

        # 중간 프레임 - 인코딩 선택 및 미리보기
        middle_frame = ttk.Frame(self.root, padding="10")
        middle_frame.pack(fill=tk.BOTH, expand=True)

        # 인코딩 선택
        enc_frame = ttk.Frame(middle_frame)
        enc_frame.pack(fill=tk.X, pady=5)

        ttk.Label(enc_frame, text="인코딩:").pack(side=tk.LEFT)
        self.encoding_var = tk.StringVar()
        self.encoding_combo = ttk.Combobox(enc_frame, textvariable=self.encoding_var,
                                            state="readonly", width=20)
        self.encoding_combo.pack(side=tk.LEFT, padx=5)
        self.encoding_combo.bind("<<ComboboxSelected>>", self._on_encoding_changed)

        # 자동 감지된 인코딩 표시
        self.detected_label = ttk.Label(enc_frame, text="", foreground="green")
        self.detected_label.pack(side=tk.LEFT, padx=10)

        # 미리보기 텍스트 위젯 (높이 제한)
        preview_frame = ttk.LabelFrame(middle_frame, text="미리보기 (첫 10줄)", padding="5")
        preview_frame.pack(fill=tk.X, pady=5)

        # Text 위젯에 높이 직접 지정 (약 10줄)
        self.preview_text = tk.Text(preview_frame, wrap=tk.NONE, font=("Consolas", 10), height=12)
        self.preview_text.pack(fill=tk.BOTH, expand=True)

        # 가로 스크롤바
        h_scroll = ttk.Scrollbar(preview_frame, orient=tk.HORIZONTAL, command=self.preview_text.xview)
        h_scroll.pack(side=tk.BOTTOM, fill=tk.X)
        self.preview_text.config(xscrollcommand=h_scroll.set)

        # 하단 프레임 - 제작자 정보
        footer_frame = ttk.Frame(self.root, padding="10")
        footer_frame.pack(fill=tk.X, side=tk.BOTTOM)

        footer_label = ttk.Label(footer_frame, text="데이터 분석 & 개발\n개발 : 박요한\nContact : dyrkd12@naver.com",
                                 justify=tk.CENTER, foreground="gray")
        footer_label.pack()

    def _select_file(self):
        """파일 선택 다이얼로그"""
        file_path = filedialog.askopenfilename(
            title="CSV 파일 선택",
            filetypes=[("CSV 파일", "*.csv"), ("모든 파일", "*.*")]
        )

        if file_path:
            self.input_file = file_path
            self.file_label.config(text=Path(file_path).name)
            self._detect_and_preview()

    def _detect_and_preview(self):
        """인코딩 감지 및 미리보기 생성"""
        self.preview_data = {}
        working_encodings = []

        # chardet로 자동 감지
        try:
            with open(self.input_file, 'rb') as f:
                raw_data = f.read(10000)  # 앞부분만 읽어서 감지
                result = chardet.detect(raw_data)
                self.detected_encoding = result['encoding']
                confidence = result['confidence']
                self.detected_label.config(
                    text=f"자동 감지: {self.detected_encoding} (신뢰도: {confidence:.1%})"
                )
        except Exception as e:
            self.detected_label.config(text=f"자동 감지 실패: {e}")

        # 각 인코딩으로 읽어보기
        for enc in self.ENCODINGS:
            try:
                df = pd.read_csv(self.input_file, encoding=enc, nrows=10)
                self.preview_data[enc] = df
                working_encodings.append(enc)
            except Exception:
                pass

        if working_encodings:
            self.encoding_combo['values'] = working_encodings

            # 자동 감지된 인코딩이 있으면 우선 선택
            if self.detected_encoding in working_encodings:
                self.encoding_combo.set(self.detected_encoding)
            else:
                self.encoding_combo.set(working_encodings[0])

            self._on_encoding_changed(None)
            self.convert_btn.config(state="normal")
        else:
            messagebox.showerror("오류", "파일을 읽을 수 있는 인코딩을 찾지 못했습니다.")
            self.encoding_combo['values'] = []
            self.preview_text.delete(1.0, tk.END)

    def _on_encoding_changed(self, event):
        """인코딩 선택 변경 시 미리보기 업데이트"""
        enc = self.encoding_var.get()
        if enc and enc in self.preview_data:
            df = self.preview_data[enc]
            self.preview_text.delete(1.0, tk.END)
            self.preview_text.insert(1.0, df.to_string())
            # 버튼 텍스트 동적 변경
            self.convert_btn.config(text=f"{enc} → UTF-8 변환 저장")

    def _convert_and_save(self):
        """UTF-8로 변환하여 저장"""
        if not self.input_file:
            return

        enc = self.encoding_var.get()
        if not enc:
            messagebox.showwarning("경고", "인코딩을 선택해주세요.")
            return

        # 저장 경로 선택
        default_name = Path(self.input_file).stem + "_utf8.csv"
        save_path = filedialog.asksaveasfilename(
            title="변환된 파일 저장",
            defaultextension=".csv",
            initialfile=default_name,
            filetypes=[("CSV 파일", "*.csv"), ("모든 파일", "*.*")]
        )

        if save_path:
            try:
                # 선택한 인코딩으로 읽어서 UTF-8로 저장
                df = pd.read_csv(self.input_file, encoding=enc)
                df.to_csv(save_path, index=False, encoding='utf-8-sig')

                messagebox.showinfo("성공", f"변환 완료!\n\n저장 경로: {save_path}")
            except Exception as e:
                messagebox.showerror("오류", f"변환 실패: {e}")


def main():
    root = tk.Tk()
    app = CSVConverter(root)
    root.mainloop()


if __name__ == "__main__":
    main()
