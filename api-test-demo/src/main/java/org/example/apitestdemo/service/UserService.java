package org.example.apitestdemo.service;
import jakarta.annotation.Resource;
import org.example.apitestdemo.entity.User;
import org.example.apitestdemo.mapper.UserMapper;
import org.springframework.stereotype.Service;

@Service
public class UserService {
    @Resource
    private UserMapper userMapper;
    public User getUserById(Integer id){
        return userMapper.getUserById(id);
    }

    public String addUser(User user){
        int row = userMapper.addUser(user);
        return row > 0 ? "添加成功！":"添加失败";
    }

    public String updateUser(User user){
        int res = userMapper.updateUser(user);
        return res > 0 ? "更新成功" : "您要更新的数据不存在";
    }

    public String deleteUser(Integer id){
        int res = userMapper.deleteUser(id);
        return res > 0 ? "删除成功" : "您要删除的数据不存在";
    }
}
