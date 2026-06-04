import itertools
import sys

teams_list = []
match_schedule = []

def input_teams():
    global teams_list
    print("\n--- NHẬP DANH SÁCH ---")
    raw_input = input("Nhập các đội (cách nhau bởi dấu phẩy): ")
    
    cleaned_teams = [team.strip().upper() for team in raw_input.split(',') if team.strip()]
    
    teams_list = []
    for team in cleaned_teams:
        if team not in teams_list:
            teams_list.append(team)
            
    print(f"Đã ghi nhận {len(teams_list)} đội: {teams_list}")

def create_schedule():
    global match_schedule
    print("\n--- LỊCH THI ĐẤU VÒNG BẢNG ---")
    
    if len(teams_list) < 2:
        print("Lỗi: Cần tối thiểu 2 đội để tạo lịch thi đấu.")
        return
        
    match_schedule = [f"{match[0]} vs {match[1]}" for match in itertools.combinations(teams_list, 2)]
    
    for idx, match in enumerate(match_schedule, start=1):
        print(f"{idx}. {match}")
    print(f"Tổng số trận đấu: {len(match_schedule)} trận.")

def generate_match_ids():
    print("\n--- MÃ TRẬN ĐẤU (MATCH ID) ---")
    
    if not match_schedule:
        print("Lỗi: Vui lòng tạo lịch thi đấu trước khi sinh mã ID.")
        return
        
    for idx, match in enumerate(match_schedule, start=1):
        teams = match.split(' vs ')
        team_a = teams[0]
        team_b = teams[1]
        
        team_a_code = f"{team_a[:3]:X<3}"
        team_b_code = f"{team_b[:3]:X<3}"
        
        match_id = f"M{idx:02d}-{team_a_code}-{team_b_code}"
        
        print(f"Trận {idx} ({match}) -> ID: {match_id}")

def exit_system():
    print("\n==============================================")
    print("Hệ thống đã đóng. Tạm biệt!")
    print("==============================================")
    sys.exit()

def display_menu():
    while True:
        print("\n============= ESPORTS MATCHMAKER =============")
        print("1. Nhập danh sách Đội tuyển")
        print("2. Tạo lịch thi đấu (Combinations)")
        print("3. Tạo mã trận đấu tự động (F-String & Cắt chuỗi)")
        print("4. Đóng hệ thống")
        print("==============================================")
        
        choice = input("Chọn chức năng (1-4): ").strip()
        
        if choice == '1':
            input_teams()
        elif choice == '2':
            create_schedule()
        elif choice == '3':
            generate_match_ids()
        elif choice == '4':
            exit_system()
        else:
            print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 4!")

if __name__ == "__main__":
    display_menu()
