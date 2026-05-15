package org.example.apitestdemo.controller;
import jakarta.annotation.Resource;
import jakarta.validation.Valid;
import org.example.apitestdemo.entity.User;
import org.example.apitestdemo.service.UserService;
import org.springframework.web.bind.annotation.*;


// 编写对外接口
@RestController
@RequestMapping("/api/user")
public class UserController {
    @Resource
    private UserService userService;
    //查找用户
    @GetMapping("/get")
    public User get(@RequestParam Integer id){
        return userService.getUserById(id);
    }
    //新增用户
    @PostMapping("/add")
    public String add(@Valid @RequestBody User user){
        return userService.addUser(user);
    }

    //更新老用户信息
    @PutMapping("/update")
    public String update(@RequestBody User user){
        return userService.updateUser(user);
    }

    //删除用户(根据id删除对象)
    @DeleteMapping("/delete")
    public String delete(@RequestParam Integer id){
        return userService.deleteUser(id);
    }
}
