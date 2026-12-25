<?php

namespace App\Http\Controllers\Api;

use App\Http\Controllers\Controller;
use App\Models\Product;
use Illuminate\Http\Request;
use Illuminate\Support\Facades\Validator;

class ProductController extends Controller
{
    private function input(Request $request): array
    {
        $v = Validator::make($request->json()->all(), [
            'name' => 'required|string|max:120',
            'price' => 'required|numeric|between:0,99999999.99|decimal:0,2',
        ]);
        abort_if($v->fails() || is_string($request->json('price')), 400);
        return $v->validated();
    }

    public function index() { return Product::all(['id','name','price']); }

    public function store(Request $request)
    {
        return response()->json(Product::create($this->input($request)), 201);
    }

    public function show(int $id) { return Product::findOrFail($id); }

    public function update(Request $request, int $id)
    {
        $product = Product::findOrFail($id);
        $product->update($this->input($request));
        return $product;
    }

    public function destroy(int $id)
    {
        Product::findOrFail($id)->delete();
        return response()->noContent();
    }
}
