import click
from app.math_ops import power, fibonacci, factorial
from app.models import MathRequest
from app.database import log_request
from app.cache import get_from_cache, save_to_cache


@click.group()
def cli():
    pass


@cli.command()
@click.option('--x', type=int, required=True, help='Baza numerica')
@click.option('--y', type=int, required=True, help='Exponentul')
def pow(x, y):
    try:
        request = MathRequest(operation="pow", input_data={"x": x, "y": y})
        cached = get_from_cache(request.operation, request.input_data)
        if cached is not None:
            click.echo(f"[CACHE] Rezultat: {x}^{y} = {cached}")
            return
        result = power(x, y)
        save_to_cache(request.operation, request.input_data, result)
        log_request(request.operation, request.input_data, result)
        click.echo(f"Rezultat: {x}^{y} = {result}")
    except Exception as e:
        click.echo(f"Eroare: {e}")


@cli.command()
@click.option('--n', type=int, required=True, help='Indice in sirul Fibonacci')
def fibonacci_cmd(n):
    try:
        request = MathRequest(operation="fibonacci", input_data={"n": n})
        cached = get_from_cache(request.operation, request.input_data)
        if cached is not None:
            click.echo(f"[CACHE] Rezultat: Fib({n}) = {cached}")
            return
        result = fibonacci(n)
        save_to_cache(request.operation, request.input_data, result)
        log_request(request.operation, request.input_data, result)
        click.echo(f"Rezultat: Fib({n}) = {result}")
    except Exception as e:
        click.echo(f"Eroare: {e}")


@cli.command()
@click.option('--n', type=int, required=True, help='Numar pentru factorial')
def factorial_cmd(n):
    try:
        request = MathRequest(operation="factorial", input_data={"n": n})
        cached = get_from_cache(request.operation, request.input_data)
        if cached is not None:
            click.echo(f"[CACHE] Rezultat: {n}! = {cached}")
            return
        result = factorial(n)
        save_to_cache(request.operation, request.input_data, result)
        log_request(request.operation, request.input_data, result)
        click.echo(f"Rezultat: {n}! = {result}")
    except Exception as e:
        click.echo(f"Eroare: {e}")


if __name__ == "__main__":
    cli()
