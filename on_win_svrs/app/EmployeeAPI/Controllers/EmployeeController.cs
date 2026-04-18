using Microsoft.AspNetCore.Mvc;
using Microsoft.Data.SqlClient;
using Dapper;

[ApiController]
[Route("api/employees")]
public class EmployeeController : ControllerBase
{
    private readonly IConfiguration _config;

    public EmployeeController(IConfiguration config)
    {
        _config = config;
    }

    private SqlConnection GetConnection()
    {
        return new SqlConnection(_config.GetConnectionString("DefaultConnection"));
    }

    [HttpGet]
    public async Task<IActionResult> GetEmployees()
    {
        using var conn = GetConnection();
        var data = await conn.QueryAsync<Employee>("SELECT * FROM Employees");
        return Ok(data);
    }

    [HttpPost]
    public async Task<IActionResult> AddEmployee(Employee emp)
    {
        using var conn = GetConnection();
        await conn.ExecuteAsync("INSERT INTO Employees (name, role) VALUES (@Name, @Role)", emp);
        return Ok();
    }

    [HttpPut("{id}")]
    public async Task<IActionResult> UpdateEmployee(int id, Employee emp)
    {
        using var conn = GetConnection();
        await conn.ExecuteAsync("UPDATE Employees SET name=@Name, role=@Role WHERE id=@Id",
            new { emp.Name, emp.Role, Id = id });
        return Ok();
    }

    [HttpDelete("{id}")]
    public async Task<IActionResult> DeleteEmployee(int id)
    {
        using var conn = GetConnection();
        await conn.ExecuteAsync("DELETE FROM Employees WHERE id=@Id", new { Id = id });
        return Ok();
    }
}