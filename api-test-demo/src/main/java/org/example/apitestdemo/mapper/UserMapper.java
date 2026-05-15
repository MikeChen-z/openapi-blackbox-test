package org.example.apitestdemo.mapper;
import org.apache.ibatis.annotations.*;
import org.example.apitestdemo.entity.User;

@Mapper
public interface UserMapper {
    // 查询语句后面加上语句才不会报错！
    @Select("SELECT * FROM user WHERE id = #{id}")
    User getUserById(Integer id);
    // 插入数据,返回插入数据是否成功
    @Insert("INSERT INTO user(name,age) VALUES(#{name},#{age})")
    int addUser(User user);

    //更新用户表的信息
    @Update("UPDATE user SET name=#{name},age=#{age} WHERE id = #{id}")
    int updateUser(User user);

    //删除用户表中的信息
    @Delete("DELETE FROM user WHERE id = #{id}")
    int deleteUser(Integer id);
}
