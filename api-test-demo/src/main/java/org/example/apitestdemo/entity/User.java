package org.example.apitestdemo.entity;

import jakarta.validation.constraints.NotBlank;

public class User {
    private Integer id;
    @NotBlank(message = "用户名不能为空")
    private String name;
    private Integer age;

    public Integer getAge() {
        return age;
    }

    public void setAge(Integer age) {
        this.age = age;
    }

    public String getName() {
        return name;
    }

    public void setName(String name) {
        this.name = name;
    }

    public Integer getId() {
        return id;
    }

    public void setId(Integer id) {
        this.id = id;
    }
}
