import time
import random
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException

# Cấu hình driver và URL
driver = webdriver.Chrome()
BASE_URL = "http://127.0.0.1:8000"

# Cấu hình log
def log_result(test_name, status, message=""):
    """Hàm ghi log kết quả test"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_message = f"[{timestamp}] - TEST: {test_name} | STATUS: {status.upper()} | MESSAGE: {message}\n"
    print(log_message)
    with open("test_log.txt", "a", encoding="utf-8") as f:
        f.write(log_message)

def setup_test():
    """Thiết lập ban đầu cho mỗi test case"""
    driver.get(BASE_URL)
    time.sleep(1) # Chờ 1 giây để trang tải

def tear_down_test():
    """Dọn dẹp sau mỗi test case"""
    time.sleep(2) # Chờ 2 giây để người dùng quan sát kết quả
    
# --- Các hàm test case chi tiết ---
# (Phần này giữ nguyên như code trước đó)
def test_01_empty_fields():
    """Kiểm tra chức năng khi tất cả các trường bị bỏ trống"""
    test_name = "TCTSV_FUNC_03 - Bỏ trống tất cả các trường"
    setup_test()
    try:
        driver.find_element(By.CSS_SELECTOR, "input[type='submit']").click()
        time.sleep(1)
        assert "Mã sinh viên không được để trống!" in driver.page_source
        assert "Họ và tên không được để trống!" in driver.page_source
        assert "Số điện thoại không được để trống!" in driver.page_source
        assert "Địa chỉ không được để trống!" in driver.page_source
        log_result(test_name, "PASS", "Thông báo lỗi cho các trường trống hiển thị đúng.")
    except AssertionError as e:
        log_result(test_name, "FAIL", f"Lỗi: {e}")
    finally:
        tear_down_test()

def test_02_invalid_ma_sv_length():
    """Kiểm tra mã sinh viên ít hơn 6 ký tự"""
    test_name = "TCTSV_MSV_02 - Mã sinh viên ít hơn 6 ký tự"
    setup_test()
    try:
        driver.find_element(By.ID, "id").send_keys("SV123") # Ít hơn 6 ký tự
        driver.find_element(By.ID, "name").send_keys("Nguyễn Văn A")
        driver.find_element(By.ID, "phone").send_keys("0987654321")
        driver.find_element(By.ID, "address").send_keys("Hà Nội")
        driver.find_element(By.CSS_SELECTOR, "input[type='submit']").click()
        time.sleep(1)
        assert "Mã sinh viên phải từ 6 ký tự" in driver.page_source
        log_result(test_name, "PASS", "Thông báo lỗi cho mã sinh viên quá ngắn hiển thị đúng.")
    except AssertionError as e:
        log_result(test_name, "FAIL", f"Lỗi: {e}")
    finally:
        tear_down_test()

def test_03_invalid_ma_sv_special_chars():
    """Kiểm tra mã sinh viên chứa ký tự đặc biệt"""
    test_name = "TCTSV_MSV_03 - Mã sinh viên chứa ký tự đặc biệt"
    setup_test()
    try:
        driver.find_element(By.ID, "id").send_keys("SV@1234")
        driver.find_element(By.CSS_SELECTOR, "input[type='submit']").click()
        time.sleep(1)
        assert "Mã sinh viên phải từ 6 ký tự, chỉ gồm chữ và số!" in driver.page_source
        log_result(test_name, "PASS", "Thông báo lỗi cho mã sinh viên chứa ký tự đặc biệt hiển thị đúng.")
    except AssertionError as e:
        log_result(test_name, "FAIL", f"Lỗi: {e}")
    finally:
        tear_down_test()

def test_04_invalid_ho_ten_contains_numbers():
    """Kiểm tra họ tên chứa số"""
    test_name = "TCTSV_HT_02 - Họ và tên chứa số"
    setup_test()
    try:
        driver.find_element(By.ID, "id").send_keys("SV123456")
        driver.find_element(By.ID, "name").send_keys("Nguyễn Văn A1")
        driver.find_element(By.ID, "phone").send_keys("0987654321")
        driver.find_element(By.ID, "address").send_keys("Hà Nội")
        driver.find_element(By.CSS_SELECTOR, "input[type='submit']").click()
        time.sleep(1)
        assert "Họ tên phải viết hoa chữ cái đầu, không chứa số/ký tự đặc biệt!" in driver.page_source
        log_result(test_name, "PASS", "Thông báo lỗi cho họ tên chứa số hiển thị đúng.")
    except AssertionError as e:
        log_result(test_name, "FAIL", f"Lỗi: {e}")
    finally:
        tear_down_test()
        
def test_05_invalid_phone_format():
    """Kiểm tra số điện thoại sai định dạng"""
    test_name = "TCTSV_SĐT_04 - Số điện thoại chứa ký tự chữ"
    setup_test()
    try:
        driver.find_element(By.ID, "id").send_keys("SV123456")
        driver.find_element(By.ID, "name").send_keys("Nguyễn Văn A")
        driver.find_element(By.ID, "phone").send_keys("098a654321")
        driver.find_element(By.ID, "address").send_keys("Hà Nội")
        driver.find_element(By.CSS_SELECTOR, "input[type='submit']").click()
        time.sleep(1)
        assert "Số điện thoại phải bắt đầu bằng 0 và có 10-11 số!" in driver.page_source
        log_result(test_name, "PASS", "Thông báo lỗi cho số điện thoại chứa chữ hiển thị đúng.")
    except AssertionError as e:
        log_result(test_name, "FAIL", f"Lỗi: {e}")
    finally:
        tear_down_test()

def test_06_invalid_address_length():
    """Kiểm tra địa chỉ ít hơn 5 ký tự"""
    test_name = "TCTSV_ĐC_02 - Địa chỉ ít hơn 5 ký tự"
    setup_test()
    try:
        driver.find_element(By.ID, "id").send_keys("SV123456")
        driver.find_element(By.ID, "name").send_keys("Nguyễn Văn A")
        driver.find_element(By.ID, "phone").send_keys("0987654321")
        driver.find_element(By.ID, "address").send_keys("HN") # Ít hơn 5 ký tự
        driver.find_element(By.CSS_SELECTOR, "input[type='submit']").click()
        time.sleep(1)
        assert "Địa chỉ phải từ 5 ký tự trở lên!" in driver.page_source
        log_result(test_name, "PASS", "Thông báo lỗi cho địa chỉ quá ngắn hiển thị đúng.")
    except AssertionError as e:
        log_result(test_name, "FAIL", f"Lỗi: {e}")
    finally:
        tear_down_test()
        
def test_07_add_existing_ma_sv():
    """Kiểm tra thêm sinh viên với mã đã tồn tại"""
    test_name = "TCTSV_FUNC_02 - Mã sinh viên đã tồn tại"
    setup_test()
    try:
        # Lấy một mã sinh viên đã có trong bảng
        existing_id = driver.find_element(By.XPATH, "//table/tbody/tr[1]/td[1]").text
        
        driver.find_element(By.ID, "id").send_keys(existing_id)
        driver.find_element(By.ID, "name").send_keys("Nguyễn Văn Thử")
        driver.find_element(By.ID, "phone").send_keys("0987654321")
        driver.find_element(By.ID, "address").send_keys("Hà Nội")
        driver.find_element(By.CSS_SELECTOR, "input[type='submit']").click()
        time.sleep(1)
        
        # Thông báo lỗi Mã sinh viên đã tồn tại! được hiển thị ở đầu trang
        assert "Mã sinh viên đã tồn tại!" in driver.page_source
        log_result(test_name, "PASS", "Thông báo lỗi 'Mã sinh viên đã tồn tại!' hiển thị đúng.")
    except (NoSuchElementException, AssertionError) as e:
        log_result(test_name, "FAIL", f"Lỗi: {e}")
    finally:
        tear_down_test()

def test_08_valid_student():
    """Kiểm tra thêm mới sinh viên với dữ liệu hợp lệ"""
    test_name = "TCTSV_FUNC_01 - Thêm mới thành công"
    setup_test()
    unique_id = f"SV{int(time.time())}{random.randint(100, 999)}"
    try:
        driver.find_element(By.ID, "id").send_keys(unique_id)
        driver.find_element(By.ID, "name").send_keys("Nguyễn Văn Anh")
        driver.find_element(By.ID, "phone").send_keys("0123456789")
        driver.find_element(By.ID, "address").send_keys("Hà Nội")
        driver.find_element(By.CSS_SELECTOR, "input[type='submit']").click()
        time.sleep(2)
        
        # Kiểm tra thông báo thành công và sinh viên xuất hiện trong bảng
        assert "Thêm mới thành công" in driver.page_source
        assert unique_id in driver.page_source
        log_result(test_name, "PASS", f"Sinh viên {unique_id} đã được thêm thành công và hiển thị trong danh sách.")
    except AssertionError as e:
        log_result(test_name, "FAIL", f"Lỗi: {e}")
    finally:
        tear_down_test()


# --- Hàm tạo báo cáo thống kê ---
def generate_report():
    """Tạo báo cáo thống kê từ file test_log.txt"""
    pass_count = 0
    fail_count = 0
    total_tests = 0
    try:
        with open("test_log.txt", "r", encoding="utf-8") as f:
            for line in f:
                if "TEST:" in line:
                    total_tests += 1
                    if "STATUS: PASS" in line:
                        pass_count += 1
                    elif "STATUS: FAIL" in line:
                        fail_count += 1
    except FileNotFoundError:
        print("\nKhông tìm thấy file log test_log.txt. Vui lòng chạy lại các test case.")
        return

    print("\n" + "="*40)
    print("        BÁO CÁO KẾT QUẢ KIỂM THỬ")
    print("="*40)
    print(f"Tổng số test case đã chạy: {total_tests}")
    print(f"Số test case thành công:  {pass_count}")
    print(f"Số test case thất bại:    {fail_count}")
    print("-" * 40)
    if total_tests > 0:
        pass_rate = (pass_count / total_tests) * 100
        print(f"Tỷ lệ thành công:         {pass_rate:.2f}%")
    else:
        print("Không có test case nào được chạy.")
    print("="*40 + "\n")

# --- Chạy tất cả các test case và tạo báo cáo ---
if __name__ == "__main__":
    # Xóa file log cũ trước khi chạy
    try:
        with open("test_log.txt", "w"):
            pass
    except IOError:
        pass

    print("--- BẮT ĐẦU CHẠY BỘ KIỂM THỬ TỰ ĐỘNG ---")
    log_result("Khởi động", "INFO", "Bắt đầu chạy các test case tự động.")
    
    test_01_empty_fields()
    test_02_invalid_ma_sv_length()
    test_03_invalid_ma_sv_special_chars()
    test_04_invalid_ho_ten_contains_numbers()
    test_05_invalid_phone_format()
    test_06_invalid_address_length()
    test_07_add_existing_ma_sv()
    test_08_valid_student()
    
    log_result("Kết thúc", "INFO", "Đã hoàn thành tất cả test case.")
    print("--- KẾT THÚC BỘ KIỂM THỬ TỰ ĐỘNG ---")
    
    # Gọi hàm tạo báo cáo sau khi tất cả test case đã chạy
    generate_report()

    driver.quit()