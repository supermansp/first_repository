from user import User
from database import Database
from typing import List, Optional
import re

class UserManager:
    """用户管理器"""
    
    def __init__(self, db: Database):
        self.db = db
    
    def validate_email(self, email: str) -> bool:
        """验证邮箱格式"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
    
    def create_user(self, username: str, email: str, password: str) -> bool:
        """创建新用户"""
        if not self.validate_email(email):
            print("❌ 邮箱格式不正确")
            return False
        
        if len(password) < 6:
            print("❌ 密码长度至少为 6 个字符")
            return False
        
        if self.db.user_exists(username, email):
            print("❌ 用户名或邮箱已存在")
            return False
        
        if self.db.add_user(username, email, password):
            print(f"✅ 用户 '{username}' 创建成功")
            return True
        return False
    
    def get_user(self, user_id: int) -> Optional[User]:
        """获取用户信息"""
        return self.db.get_user(user_id)
    
    def get_all_users(self) -> List[User]:
        """获取所有用户"""
        return self.db.get_all_users()
    
    def update_user(self, user_id: int, **kwargs) -> bool:
        """更新用户信息"""
        return self.db.update_user(user_id, **kwargs)
    
    def delete_user(self, user_id: int) -> bool:
        """删除用户"""
        if self.db.delete_user(user_id):
            print(f"✅ 用户 ID {user_id} 已删除")
            return True
        print("❌ 删除失败")
        return False
    
    def list_users(self):
        """列出所有用户"""
        users = self.get_all_users()
        if not users:
            print("📋 暂无用户")
            return
        
        print("\n" + "="*60)
        print(f"{'ID':<5} {'用户名':<15} {'邮箱':<25} {'创建时间':<15}")
        print("="*60)
        for user in users:
            print(f"{user.user_id:<5} {user.username:<15} {user.email:<25} {user.created_at:<15}")
        print("="*60 + "\n")