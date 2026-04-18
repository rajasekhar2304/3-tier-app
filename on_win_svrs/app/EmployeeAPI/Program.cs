using Microsoft.Extensions.Hosting;

var builder = WebApplication.CreateBuilder(args);

// Enable Windows Service
builder.Host.UseWindowsService();

builder.Services.AddControllers();

// Bind to network
builder.WebHost.UseUrls("http://0.0.0.0:5000");

var app = builder.Build();

app.MapControllers();

app.Run();