<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;

class Product extends Model
{
    protected $hidden = ['created_at'];
    public $timestamps = false;
    protected $fillable = ['name', 'price'];
    protected $casts = ['price' => 'float'];
}


