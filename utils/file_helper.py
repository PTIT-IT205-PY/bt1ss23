import logging
import logging
import os

logging.basicConfig(
    level="INFO"
)

def create_log_dir(dir_name: str) -> None:
    try:
        os.mkdir(dir_name)
        logging.info("[INFO] Khởi tạo hệ thống lưu trữ log hành trình... Thành công.")

    except FileExistsError:
        logging.error("[ERROR] File đã tồn tại")